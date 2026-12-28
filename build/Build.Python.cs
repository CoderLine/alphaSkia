using System;
using System.Collections.Generic;
using System.Text.Json.Nodes;
using JetBrains.Annotations;
using Fallout.Common;
using Fallout.Common.IO;
using Fallout.Common.Tooling;
using Fallout.Common.Utilities.Collections;
using Serilog;
using static Fallout.Common.EnvironmentInfo;

partial class Build
{
    [PublicAPI]
    public Target Python => t => t
        .DependsOn(PythonPack);

    // The wheel tags state what the libraries need: glibc 2.38 on Linux, macOS 11.
    (TargetOperatingSystem TargetOs, Architecture Architecture, string LibName, string WheelTag)[] AllPythonWheels =>
    [
        (TargetOperatingSystem.Windows, Architecture.X64, "libalphaskia.dll", "win_amd64"),
        (TargetOperatingSystem.Windows, Architecture.X86, "libalphaskia.dll", "win32"),
        (TargetOperatingSystem.Windows, Architecture.Arm64, "libalphaskia.dll", "win_arm64"),
        (TargetOperatingSystem.Linux, Architecture.X64, "libalphaskia.so", "manylinux_2_38_x86_64"),
        (TargetOperatingSystem.Linux, Architecture.X86, "libalphaskia.so", "manylinux_2_38_i686"),
        (TargetOperatingSystem.Linux, Architecture.Arm, "libalphaskia.so", "manylinux_2_38_armv7l"),
        (TargetOperatingSystem.Linux, Architecture.Arm64, "libalphaskia.so", "manylinux_2_38_aarch64"),
        (TargetOperatingSystem.MacOs, Architecture.X64, "libalphaskia.dylib", "macosx_11_0_x86_64"),
        (TargetOperatingSystem.MacOs, Architecture.Arm64, "libalphaskia.dylib", "macosx_11_0_arm64")
    ];

    [PublicAPI]
    public Target PythonPack => t => t
        .Unlisted()
        .DependsOn(PythonBuild)
        .Executes(() =>
        {
            var pythonPackage = RootDirectory / "lib" / "python";
            if (Rebuild)
            {
                (pythonPackage / "dist").DeleteDirectory();
            }

            var python = CreatePythonEnvironment("python-build");
            python("-m pip install --disable-pip-version-check build==1.6.1 twine==7.0.0");

            foreach (var (targetOs, architecture, libName, wheelTag) in AllPythonWheels)
            {
                var lib = DistBasePath / GetLibDirectory("libalphaskia", Variant.Shared, targetOs, architecture) / libName;
                if (IsLocalBuild && !lib.FileExists())
                {
                    Log.Debug("Skipping {WheelTag}, {Lib} was not built", wheelTag, lib);
                    continue;
                }

                python("-m build --wheel",
                    environmentVariables: Variables
                        .ToDictionary(x => x.Key, x => x.Value)
                        .SetKeyValue("ALPHASKIA_LIB", lib)
                        .SetKeyValue("ALPHASKIA_WHEEL_TAG", wheelTag)
                        .AsReadOnly(),
                    workingDirectory: pythonPackage);
            }

            python($"-m twine check --strict {pythonPackage / "dist" / "*.whl"}");

            if (IsLocalBuild)
            {
                if (Rebuild)
                {
                    (RootDirectory / "dist" / "wheels").DeleteDirectory();
                }

                foreach (var wheel in (pythonPackage / "dist").GetFiles("*.whl"))
                {
                    wheel.Copy(RootDirectory / "dist" / "wheels" / wheel.Name, ExistsPolicy.MergeAndOverwrite);
                }
            }
        });

    [PublicAPI]
    public Target PythonBuild => t => t
        .Unlisted()
        .DependsOn(PrepareGitHubArtifacts)
        .Executes(PythonWriteVersionInfo);

    // PEP 440 has no free text labels, only local versions can contain one
    string PythonVersion
    {
        get
        {
            string version;
            if (IsLocalBuild)
            {
                version = $"{VersionInfo.FileVersion.ToString(3)}+local.{VersionInfo.FileVersion.Revision}";
            }
            else if (!IsReleaseBuild)
            {
                version = $"{VersionInfo.FileVersion.ToString(3)}a{VersionInfo.FileVersion.Revision}";
            }
            else
            {
                version = $"{VersionInfo.FileVersion.ToString(3)}";
            }

            return version;
        }
    }

    void PythonWriteVersionInfo()
    {
        // fields of the [project] table, added by lib/python/hatch_build.py
        var project = new JsonObject
        {
            ["version"] = PythonVersion,
            ["license"] = VersionInfo.LicenseSpdx,
            ["authors"] = new JsonArray(new JsonObject
            {
                ["name"] = VersionInfo.AuthorName
            }),
            ["urls"] = new JsonObject
            {
                ["Homepage"] = VersionInfo.ProjectUrl,
                ["Repository"] = VersionInfo.GitUrlHttp,
                ["Issues"] = VersionInfo.IssuesUrl
            }
        };
        (RootDirectory / "lib" / "python" / "version_info.json").WriteAllText(project.ToJsonString());
    }

    [PublicAPI]
    public Target PythonTest => t => t
        .DependsOn(PrepareGitHubArtifacts)
        .Executes(() =>
        {
            var python = CreatePythonEnvironment("python-test");
            python("-m pip install --disable-pip-version-check pytest");
            python($"-m pip install --disable-pip-version-check --no-index --find-links {RootDirectory / "dist" / "wheels"} alphaskia=={PythonVersion}");

            Log.Information("Testing with Python and version {PythonVersion} (OS fonts)", PythonVersion);
            python("-m pytest", workingDirectory: RootDirectory / "test" / "python");

            Log.Information("Testing with Python and version {PythonVersion} (FreeType fonts)", PythonVersion);
            python("-m pytest --freetype", workingDirectory: RootDirectory / "test" / "python");
        });

    /// <summary>
    /// Creates an empty virtual environment, packages are never installed into the Python installation itself.
    /// </summary>
    Tool CreatePythonEnvironment(string name)
    {
        var directory = TemporaryDirectory / name;
        PythonTool($"-m venv --clear {directory}");
        return ToolResolver.GetTool(directory / (OperatingSystem.IsWindows() ? "Scripts" : "bin") / $"python{ExeExtension}");
    }

    [PublicAPI]
    public Target PythonPublish => t => t
        .DependsOn(PrepareGitHubArtifacts)
        .Requires(() => IsGitHubActions)
        .Executes(() =>
        {
            var python = CreatePythonEnvironment("python-publish");
            python("-m pip install --disable-pip-version-check twine==7.0.0 pypi-attestations==0.0.32");

            // both tools authenticate with the identity of the GitHub job
            foreach (var wheel in (DistBasePath / "wheels").GlobFiles("*.whl"))
            {
                python($"-m pypi_attestations sign {wheel}");
            }

            python($"-m twine upload --non-interactive --disable-progress-bar --attestations {DistBasePath / "wheels" / "*"}");
        });
}
