using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using Fallout.Common.IO;
using Fallout.Common.Tooling;

partial class Build
{
    Tool VsWhere => ToolResolver.GetPathTool(Path.Combine(
        Environment.GetFolderPath(Environment.SpecialFolder.ProgramFilesX86), "Microsoft Visual Studio", "Installer",
        "vswhere.exe"));

    string VsInstall
    {
        get
        {
            if (!OperatingSystem.IsWindows())
            {
                return null;
            }

            try
            {
                var output = VsWhere("-latest -prerelease -property installationPath");
                return output.Select(o => o.Text).FirstOrDefault(Directory.Exists);
            }
            catch
            {
                return string.Empty;
            }
        }
    }

    /// <summary>
    /// LLVM_HOME, otherwise the Clang of the Visual Studio installation: the MSVC standard library supports only the
    /// Clang versions shipped with it.
    /// </summary>
    AbsolutePath WindowsLlvmHome
    {
        get
        {
            if (!string.IsNullOrEmpty(LlvmHome))
            {
                return LlvmHome;
            }

            var vsInstall = VsInstall;
            if (string.IsNullOrEmpty(vsInstall))
            {
                return null;
            }

            return (AbsolutePath)vsInstall / "VC" / "Tools" / "Llvm" /
                   (Architecture.Current == Architecture.Arm64 ? "ARM64" : "x64");
        }
    }

    void SetClangWindows(Dictionary<string, string> gnArgs)
    {
        if(TargetOs == TargetOperatingSystem.Windows)
        {
            var llvmHome = WindowsLlvmHome;
            if (llvmHome != null)
            {
                gnArgs["clang_win"] = llvmHome;

                // there is a problem in the BUILDCONFIG.gn of Skia looking for a version number like 16.0.0
                // but with the installation on windows it is simply 16. 
                var version = llvmHome / "lib" / "clang";
                var newestVersion = version.GetDirectories().MaxBy(d => d.Name);
                if (!string.IsNullOrEmpty(newestVersion))
                {
                    gnArgs["clang_win_version"] = newestVersion.Name;
                }
            }

            // override win_vc with the command line args
            var vsInstall = VsInstall;
            if (!string.IsNullOrEmpty(vsInstall))
            {
                AbsolutePath winVc = vsInstall;
                winVc /= "VC";
                gnArgs["win_vc"] = winVc;
            }

            AppendToFlagList(gnArgs, "extra_cflags", "'/MT', '/EHsc', '/Z7', '-D_HAS_AUTO_PTR_ETC=1'");
            AppendToFlagList(gnArgs, "extra_ldflags", "'/DEBUG:FULL'");

            // exploit mitigations: Control Flow Guard, and CET shadow stack compatibility where available
            AppendToFlagList(gnArgs, "extra_cflags", "'/guard:cf'");
            AppendToFlagList(gnArgs, "extra_ldflags", "'/guard:cf'");
            if (Architecture == Architecture.X64 || Architecture == Architecture.X86)
            {
                AppendToFlagList(gnArgs, "extra_ldflags", "'/CETCOMPAT'");
            }
        }
    }
}