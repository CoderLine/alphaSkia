using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.Encodings.Web;
using System.Text.Json;
using System.Text.Json.Nodes;
using JetBrains.Annotations;
using Fallout.Common;
using Fallout.Common.IO;
using Fallout.Common.Tooling;
using Fallout.Common.Tools.Npm;
using Fallout.Common.Utilities.Collections;
using Serilog;
using static Fallout.Common.EnvironmentInfo;

partial class Build
{
    [PublicAPI]
    public Target Node => t => t
        .DependsOn(NodePack);

    AbsolutePath[] AllNodePackages =>
    [
        RootDirectory / "lib" / "node" / "alphaskia",
        RootDirectory / "lib" / "node" / "alphaskia-windows",
        RootDirectory / "lib" / "node" / "alphaskia-linux",
        RootDirectory / "lib" / "node" / "alphaskia-macos"
    ];

    [PublicAPI]
    public Target NodePack => t => t
        .Unlisted()
        .DependsOn(NodeBuild)
        .Executes(() =>
        {
            if (Rebuild)
            {
                (RootDirectory / "lib" / "node")
                    .GetFiles("*.tgz", int.MaxValue)
                    .DeleteFiles();
            }

            foreach (var nodePackage in AllNodePackages)
            {
                NpmTasks.Npm("pack", nodePackage);
            }

            if (IsLocalBuild)
            {
                if (Rebuild)
                {
                    (RootDirectory / "dist" / "nodetars").DeleteDirectory();
                }

                foreach (var tgz in (RootDirectory / "lib" / "node").GetFiles("*.tgz", int.MaxValue))
                {
                    tgz.Copy(RootDirectory / "dist" / "nodetars" / tgz.Name, ExistsPolicy.MergeAndOverwrite);
                }

                PrepareTgzForTest();
            }
        });

    void PrepareTgzForTest()
    {
        Log.Information("Preparing TGZ files for test by creating copy without version");
        var files = new List<string>();
        // materialized as the loop adds the copies to the same directory
        var tgzFiles = (RootDirectory / "dist" / "nodetars").GetFiles("*.tgz").ToList();
        foreach (var tgz in tgzFiles)
        {
            // coderline-alphaskia-0.0.0-local.0.tgz
            var nameWithoutVersion = string.Join("-",
                                         tgz.NameWithoutExtension.Split('-').TakeWhile(p => !char.IsDigit(p[0])))
                                     + tgz.Extension;
            if (nameWithoutVersion == tgz.Name)
            {
                // copy of a previous run
                continue;
            }

            tgz.Copy(RootDirectory / "dist" / "nodetars" / nameWithoutVersion,
                ExistsPolicy.MergeAndOverwrite);
            files.Add(nameWithoutVersion);
        }

        Log.Information("Preparing TGZ files done {Files}", string.Join(", ", files));
    }

    [PublicAPI]
    public Target NodeBuild => t => t
        .Unlisted()
        .DependsOn(PrepareGitHubArtifacts)
        .Executes(() =>
        {
            NodeWritePackageJson();

            if (Rebuild)
            {
                NpmTasks.NpmRun(t => t
                    .SetProcessWorkingDirectory(RootDirectory / "lib" / "node" / "alphaskia")
                    .SetCommand("clean"));
            }

            foreach (var nodePackage in AllNodePackages)
            {
                NpmTasks.NpmInstall(s =>
                    s.SetProcessWorkingDirectory(nodePackage));
            }

            CopyNodeAddonsToPackages();

            NpmTasks.NpmRun(t => t
                .SetProcessWorkingDirectory(RootDirectory / "lib" / "node" / "alphaskia")
                .SetCommand("build"));
        });

    void NodeWritePackageJson()
    {
        string semVer;
        if (IsLocalBuild)
        {
            semVer = $"{VersionInfo.FileVersion.ToString(3)}-local.{VersionInfo.FileVersion.Revision}";
        }
        else if (!IsReleaseBuild)
        {
            semVer = $"{VersionInfo.FileVersion.ToString(3)}-alpha.{VersionInfo.FileVersion.Revision}";
        }
        else
        {
            semVer = $"{VersionInfo.FileVersion.ToString(3)}";
        }

        var packageJsons = new[]
        {
            RootDirectory / "lib" / "node" / "alphaskia" / "package.json",
            RootDirectory / "lib" / "node" / "alphaskia-linux" / "package.json",
            RootDirectory / "lib" / "node" / "alphaskia-macos" / "package.json",
            RootDirectory / "lib" / "node" / "alphaskia-windows" / "package.json"
        };

        foreach (var jsonPath in packageJsons)
        {
            var jsonContent = JsonNode.Parse(jsonPath.ReadAllText())!.AsObject();
            jsonContent["version"] = semVer;
            jsonContent["homepage"] = VersionInfo.ProjectUrl;
            jsonContent["bugs"] = new JsonObject
            {
                ["url"] = VersionInfo.IssuesUrl
            };
            jsonContent["license"] = VersionInfo.LicenseSpdx;
            jsonContent["author"] = new JsonObject
            {
                ["name"] = VersionInfo.AuthorName
            };
            jsonContent["repository"] = new JsonObject
            {
                ["type"] = "git",
                ["url"] = VersionInfo.GitUrlHttp,
                ["directory"] = RootDirectory.GetRelativePathTo(jsonPath.Parent).ToUnixRelativePath().ToString()
            };

            if (jsonContent["optionalDependencies"] is JsonObject nativePackages)
            {
                foreach (var nodePackage in AllNodePackages)
                {
                    var packageName = $"@coderline/{nodePackage.Name}";
                    if (nativePackages.ContainsKey(packageName))
                    {
                        nativePackages[packageName] = semVer;
                    }
                }
            }

            jsonPath.WriteAllText(jsonContent.ToJsonString(new JsonSerializerOptions
            {
                WriteIndented = true,
                Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping
            }));
        }
    }

    public Target NodeTest => t => t
        .DependsOn(PrepareGitHubArtifacts)
        .Executes(() =>
        {
            PrepareTgzForTest();

            // need to delete package-lock.json due to tgz hash mismatch
            Log.Information("Deleting package-lock.json to avoid integrity checks failing");
            (RootDirectory / "test" / "node" / "package-lock.json").DeleteFile();
            // local builds reuse the version number, npm would keep the previously installed packages
            (RootDirectory / "test" / "node" / "node_modules" / "@coderline").DeleteDirectory();

            NpmTasks.NpmInstall(t => t
                .SetProcessWorkingDirectory(RootDirectory / "test" / "node")
                .SetForce(true));

            Log.Information("Testing with Node with (OS fonts)");
            NpmTasks.NpmRun(t => t
                .SetProcessWorkingDirectory(RootDirectory / "test" / "node")
                .SetCommand("start"));

            Log.Information("Testing with Node with (FreeType fonts)");
            NpmTasks.NpmRun(t => t
                .SetProcessWorkingDirectory(RootDirectory / "test" / "node")
                .SetCommand("start")
                .SetArguments("--freetype"));
        });

    void CopyNodeAddonsToPackages()
    {
        foreach (var subDirectory in DistBasePath.GetDirectories())
        {
            var parts = subDirectory.Name.Split('-');
            if (parts.Length != 4 || parts[0] != "libalphaskianode" || parts[^1] != "node")
            {
                continue;
            }

            string packageName;
            if (parts[1] == TargetOperatingSystem.Windows.RuntimeIdentifier)
            {
                packageName = "alphaskia-windows";
            }
            else if (parts[1] == TargetOperatingSystem.Linux.RuntimeIdentifier)
            {
                packageName = "alphaskia-linux";
            }
            else if (parts[1] == TargetOperatingSystem.MacOs.RuntimeIdentifier)
            {
                packageName = "alphaskia-macos";
            }
            else
            {
                continue;
            }

            subDirectory.Copy(RootDirectory / "lib" / "node" / packageName / "lib" / subDirectory.Name,
                ExistsPolicy.MergeAndOverwrite, null, fi => fi.Extension != ".node");
        }
    }

    public Target NodePublish => t => t
        .DependsOn(PrepareGitHubArtifacts)
        .Requires(() => IsGitHubActions)
        .Executes(() =>
        {
            // npm does not report a missing optional dependency: alphaskia must come after its native packages.
            // Descending, 'coderline-alphaskia-<os>-<version>' sorts before 'coderline-alphaskia-<version>'.
            var tars = (DistBasePath / "nodetars").GlobFiles("*.tgz")
                .OrderByDescending(tar => tar.Name, StringComparer.Ordinal);
            foreach (var tar in tars)
            {
                var tag = (IsReleaseBuild) ? "latest" : "alpha";
                NpmTasks.Npm($"publish {tar} --access public --tag {tag}");
            }
        });
}