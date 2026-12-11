using System;
using System.Collections.Generic;
using System.IO;
using JetBrains.Annotations;
using Fallout.Common;
using Fallout.Common.IO;
using Serilog;

partial class Build
{
    [PublicAPI]
    public Target LibSkiaGitSyncDeps => t => t
        .Unlisted()
        .DependsOn(SetupDepotTools)
        .Executes(() =>
        {
            // syncing all dependencies requires a lot of disk space
            // exceeding also the availabel space on GHA runners
            // here we try to only sync dependencies we know are needed
            // This list is created based on the compile logs indicating
            // which third party modules are needed
            var requiredDependencies = new[]
            {
                "buildtools",
                "third_party/externals/harfbuzz",
                "third_party/externals/freetype",
                "third_party/externals/libpng",
                "third_party/externals/zlib",
                "third_party/externals/wuffs",
                "third_party/externals/libgrapheme",
                "third_party/externals/icu",
                "third_party/externals/unicodetools",

                // Android font manager
                "third_party/externals/expat"
            };

            return GitSyncDepsCustom(requiredDependencies);
        });

    [PublicAPI]
    public Target LibSkia => t => t
        .DependsOn(LibSkiaGitSyncDeps, LibSkiaPatchSkiaBuildFiles, InstallDependenciesLinux)
        .Requires(() => Architecture)
        .Requires(() => TargetOs)
        .Executes(BuildSkia);

    [PublicAPI]
    public Target LibSkiaPatchSkiaBuildFiles => t => t
        .Unlisted()
        .After(LibSkiaGitSyncDeps)
        .Executes(() =>
        {

            // add harfbuzz and freetype as dependency as we want it for alphaSkia
            var buildFile = SkiaPath / "BUILD.gn";
            var buildFileSource = buildFile.ReadAllText();


            var skiaGniStart = buildFileSource.IndexOf("import(\"gn/skia.gni\")", StringComparison.Ordinal);
            if (skiaGniStart == -1)
            {
                throw new IOException("BUILD.gn of skia changed, cannot patch files");
            }

            var skiaGniEnd = buildFileSource.IndexOf("\n", skiaGniStart, StringComparison.Ordinal);
            if (skiaGniEnd == -1)
            {
                throw new IOException("BUILD.gn of skia changed, cannot patch files");
            }

            buildFileSource = buildFileSource[..skiaGniEnd]
                                        + "import(\"modules/skparagraph/skparagraph.gni\")\n"
                                        + "import(\"third_party/icu/icu.gni\")\n"
                                        + "import(\"modules/skunicode/skunicode.gni\")\n"
                                        + "import(\"modules/skshaper/skshaper.gni\")\n"
                                        + buildFileSource[skiaGniEnd..];


            var skiaComponentStart = buildFileSource.IndexOf("skia_component(\"skia\")", StringComparison.Ordinal);
            if (skiaComponentStart == -1)
            {
                throw new IOException("BUILD.gn of skia changed, cannot patch files");
            }

            var depsStartMarker = "deps = [";
            var depsStart = buildFileSource.IndexOf(depsStartMarker, skiaComponentStart, StringComparison.Ordinal);
            if (depsStart == -1)
            {
                throw new IOException("BUILD.gn of skia changed, cannot patch files");
            }

            var depsListEnd = buildFileSource.IndexOf("]", depsStart, StringComparison.Ordinal);
            if (depsListEnd == -1)
            {
                throw new IOException("BUILD.gn of skia changed, cannot patch files");
            }

            var depsListStart = depsStart + depsStartMarker.Length;
            var depsList = buildFileSource.Substring(depsListStart, depsListEnd - depsListStart);
            if (!depsList.Contains("//third_party/harfbuzz"))
            {
                var newDepsList = depsList.TrimEnd('\r', '\n', '\t', ' ', ',')
                + ", \"//third_party/harfbuzz\", \"//third_party/freetype2\", skia_libgrapheme_third_party_dir, skia_icu_bidi_third_party_dir"
                ;
                buildFileSource = buildFileSource[..depsListStart]
                                  + newDepsList
                                  + buildFileSource[depsListEnd..];
            }

            var sourcesStartMarker = "sources = []";
            var sourcesStart = buildFileSource.IndexOf(sourcesStartMarker, depsListStart, StringComparison.Ordinal);
            if (sourcesStart == -1)
            {
                throw new IOException("BUILD.gn of skia changed, cannot patch files");
            }

            var sourcesEnd = buildFileSource.IndexOf("if (skia_enable_spirv_validation)", sourcesStart, StringComparison.Ordinal);
            if (sourcesEnd == -1)
            {
                throw new IOException("BUILD.gn of skia changed, cannot patch files");
            }

            var sources = buildFileSource.Substring(sourcesStart, sourcesEnd - sourcesStart);
            if (!sources.Contains("# AlphaSkia Patch FreeType and SkParagraph"))
            {
                var newSources = "# AlphaSkia Patch FreeType and SkParagraph\n";
                // ensure we have freetype available
                newSources += "  include_dirs = [ \"externals/freetype/include\" ]\n";
                newSources += "  sources += skia_ports_freetype_sources\n";
                // ensure we have the custom embedded FontMgr available (for in-memory freetype usage)
                newSources += "  sources += skia_ports_fontmgr_embedded_sources\n";
                newSources += "  sources += skia_ports_fontmgr_custom_sources\n";
                // ensure we have the OS specific font managers available
                newSources += "  if (is_win) {\n";
                newSources += "    sources += skia_ports_windows_fonts_sources\n";
                newSources += "  }\n";
                newSources += "  if (is_linux) {\n";
                newSources += "    public_deps += [ \"//third_party:fontconfig\" ]\n";
                newSources += "    sources += skia_ports_fontmgr_fontconfig_sources\n";
                newSources += "    sources += skia_ports_typeface_proxy_sources\n";
                newSources += "  }\n";
                newSources += "  if (is_android) {\n";
                newSources += "    deps += [ \"//third_party/expat\" ]\n";
                newSources += "    sources += skia_ports_fontmgr_android_sources\n";
                newSources += "    sources += skia_ports_typeface_proxy_sources\n";
                newSources += "  }\n";
                newSources += "  frameworks = []\n";
                newSources += "  if (is_mac) {\n";
                newSources += "    frameworks += [\n";
                newSources += "      \"AppKit.framework\",\n";
                newSources += "      \"ApplicationServices.framework\",\n";
                newSources += "    ]\n";
                newSources += "    sources += skia_ports_fontmgr_coretext_sources\n";
                newSources += "  }\n";
                newSources += "  if (is_ios) {\n";
                newSources += "    frameworks += [\n";
                newSources += "      \"CoreFoundation.framework\",\n";
                newSources += "      \"CoreGraphics.framework\",\n";
                newSources += "      \"CoreText.framework\",\n";
                newSources += "      \"UIKit.framework\",\n";
                newSources += "    ]\n";
                newSources += "    sources += skia_ports_fontmgr_coretext_sources\n";
                newSources += "  }\n";
                newSources += "  ";

                // Directly add some submodules to the main skia lib

                // SkShaper
                newSources += "  defines += [ \"SK_SHAPER_HARFBUZZ_AVAILABLE\", \"SK_SHAPER_UNICODE_AVAILABLE\", \"SKSHAPER_IMPLEMENTATION=1\" ]\n";
                newSources += "  sources += skia_shaper_primitive_sources\n";
                newSources += "  sources += skia_shaper_skunicode_sources\n";
                newSources += "  sources += skia_shaper_harfbuzz_sources\n";
                newSources += "  public += skia_unicode_public\n";

                // SkUnicode
                newSources += "  defines += [\"SK_UNICODE_AVAILABLE\", \"SKUNICODE_IMPLEMENTATION=1\", \"SK_UNICODE_LIBGRAPHEME_IMPLEMENTATION\" ]\n";
                newSources += "  configs += [\"//third_party/icu/config:no_cxx\"]\n";

                newSources += "  sources += skia_unicode_sources\n";
                newSources += "  sources += skia_unicode_icu_bidi_sources\n";
                newSources += "  sources += skia_unicode_bidi_subset_sources\n";
                newSources += "  sources += skia_unicode_libgrapheme_sources\n";
                newSources += "  public += skia_unicode_public\n";
                newSources += "  defines += [\n";
                newSources += "    \"U_DISABLE_RENAMING=0\",\n";
                newSources += "    \"U_USING_ICU_NAMESPACE=0\",\n";
                newSources += "    \"U_LIB_SUFFIX_C_NAME=_skia\",\n";
                newSources += "    \"U_HAVE_LIB_SUFFIX=1\",\n";
                newSources += "    \"U_DISABLE_VERSION_SUFFIX=1\",\n";
                newSources += "  ]\n";

                // SkParagraph
                newSources += "  defines += [ \"SK_ENABLE_PARAGRAPH\" ]\n";
                newSources += "  sources += skparagraph_sources\n";
                newSources += "  public += skparagraph_public\n";

                buildFileSource = buildFileSource[..sourcesEnd]
                                         + newSources
                                         + buildFileSource[sourcesEnd..];
            }

            buildFile.WriteAllText(buildFileSource);

            PatchSkiaToolchain();
            PatchCpuFeaturesTarget();
            PatchSkUnicodeEmoji();
        });

    /// <summary>
    /// NDK r26+ removed sources/android/cpufeatures/. Skia's third_party/cpu-features/BUILD.gn
    /// still hardcodes that path. We patch it to build the google/cpu_features ndk_compat shim
    /// (the official API-compatible replacement) as a proper multi-file library.
    ///
    /// The old NDK cpufeatures was a monolithic single .c file. The ndk_compat shim is a full
    /// library that requires: utils (filesystem, stack_line_reader, string_view), hardware
    /// detection (hwcaps, hwcaps_linux_or_android), and an architecture-specific impl_*.c.
    /// It also requires STACK_LINE_READER_BUFFER_SIZE=1024 injected as a compile definition
    /// (normally done by CMake via setup_include_and_definitions()).
    /// </summary>
    void PatchCpuFeaturesTarget()
    {
        var buildFile = SkiaPath / "third_party" / "cpu-features" / "BUILD.gn";
        var content = buildFile.ReadAllText();

        // Idempotent: skip if already patched
        if (content.Contains("cpu_features_dir"))
        {
            return;
        }

        buildFile.WriteAllText(
            """
            # Copyright 2016 Google Inc.
            #
            # Use of this source code is governed by a BSD-style license that can be
            # found in the LICENSE file.
            #
            # Patched by alphaSkia: NDK r26+ removed sources/android/cpufeatures/.
            # cpu_features_dir points at the google/cpu_features repo root
            # (https://github.com/google/cpu_features), the official replacement.
            # ndk_compat/ provides the API-compatible header; src/ provides the
            # implementation objects (utils + hardware detection + arch-specific).
            # STACK_LINE_READER_BUFFER_SIZE must be injected at compile time (value 1024
            # matches the default in cpu_features' CMakeLists.txt).

            declare_args() {
              cpu_features_dir = ""
            }

            import("../third_party.gni")

            third_party("cpu-features") {
              if (cpu_features_dir != "") {
                public_include_dirs = [ cpu_features_dir + "/ndk_compat" ]
                include_dirs = [ cpu_features_dir + "/include" ]
                defines = [
                  "STACK_LINE_READER_BUFFER_SIZE=1024",
                  # Android API 21+ always provides getauxval in sys/auxv.h.
                  # CMake detects this via check_symbol_exists(getauxval "sys/auxv.h" ...)
                  # and injects HAVE_STRONG_GETAUXVAL into unix_based_hardware_detection.
                  # Without it hwcaps_linux_or_android.c hits #error at the else branch.
                  "HAVE_STRONG_GETAUXVAL",
                ]
                sources = [
                  cpu_features_dir + "/ndk_compat/cpu-features.c",
                  cpu_features_dir + "/src/filesystem.c",
                  cpu_features_dir + "/src/stack_line_reader.c",
                  cpu_features_dir + "/src/string_view.c",
                  cpu_features_dir + "/src/hwcaps.c",
                  cpu_features_dir + "/src/hwcaps_linux_or_android.c",
                ]
                if (target_cpu == "arm") {
                  sources += [ cpu_features_dir + "/src/impl_arm_linux_or_android.c" ]
                } else if (target_cpu == "arm64") {
                  sources += [
                    cpu_features_dir + "/src/impl_aarch64_cpuid.c",
                    cpu_features_dir + "/src/impl_aarch64_linux_or_android.c",
                  ]
                } else if (target_cpu == "x86" || target_cpu == "x64") {
                  sources += [ cpu_features_dir + "/src/impl_x86_linux_or_android.c" ]
                }
              } else {
                public_include_dirs = [ "$ndk/sources/android/cpufeatures" ]
                sources = [ "$ndk/sources/android/cpufeatures/cpu-features.c" ]
              }
            }
            """
        );
    }

    /// <summary>
    /// The hard-coded character properties of SkUnicode, which the libgrapheme backend uses, report whole blocks like
    /// U+2600-U+27BF as emoji. SkParagraph looks up such characters only in the color emoji font when the requested
    /// families lack them, so text symbols like U+266D (flat) come out as missing glyphs. isEmoji is replaced with the
    /// Emoji property of Unicode in the version libgrapheme implements. The build fails once Skia's isEmoji changes,
    /// which is when this patch has to be checked against upstream and removed.
    /// </summary>
    void PatchSkUnicodeEmoji()
    {
        var sourceFile = SkiaPath / "modules" / "skunicode" / "src" / "SkUnicode_hardcoded.cpp";
        var source = sourceFile.ReadAllText();

        const string patchMarker = "// AlphaSkia Patch: Emoji property of Unicode 15.0";
        if (source.Contains(patchMarker, StringComparison.Ordinal))
        {
            return;
        }

        var functionStart = source.IndexOf("bool SkUnicodeHardCodedCharProperties::isEmoji(SkUnichar unichar) {",
            StringComparison.Ordinal);
        var functionEnd = functionStart == -1
            ? -1
            : source.IndexOf("bool SkUnicodeHardCodedCharProperties::isEmojiComponent(", functionStart,
                StringComparison.Ordinal);
        if (functionEnd == -1 ||
            !source[functionStart..functionEnd].Contains("{0x2600, 0x27BF}", StringComparison.Ordinal))
        {
            throw new IOException(
                "SkUnicodeHardCodedCharProperties::isEmoji of skia changed, check whether the patch is still needed");
        }

        sourceFile.WriteAllText(
            source[..functionStart] +
            $$"""
            {{patchMarker}}
            bool SkUnicodeHardCodedCharProperties::isEmoji(SkUnichar unichar) {
                // Emoji=Yes in emoji-data.txt
                static constexpr std::pair<SkUnichar, SkUnichar> emojiRanges[] = {
                    {0x0023, 0x0023}, {0x002A, 0x002A}, {0x0030, 0x0039}, {0x00A9, 0x00A9},
                    {0x00AE, 0x00AE}, {0x203C, 0x203C}, {0x2049, 0x2049}, {0x2122, 0x2122},
                    {0x2139, 0x2139}, {0x2194, 0x2199}, {0x21A9, 0x21AA}, {0x231A, 0x231B},
                    {0x2328, 0x2328}, {0x23CF, 0x23CF}, {0x23E9, 0x23F3}, {0x23F8, 0x23FA},
                    {0x24C2, 0x24C2}, {0x25AA, 0x25AB}, {0x25B6, 0x25B6}, {0x25C0, 0x25C0},
                    {0x25FB, 0x25FE}, {0x2600, 0x2604}, {0x260E, 0x260E}, {0x2611, 0x2611},
                    {0x2614, 0x2615}, {0x2618, 0x2618}, {0x261D, 0x261D}, {0x2620, 0x2620},
                    {0x2622, 0x2623}, {0x2626, 0x2626}, {0x262A, 0x262A}, {0x262E, 0x262F},
                    {0x2638, 0x263A}, {0x2640, 0x2640}, {0x2642, 0x2642}, {0x2648, 0x2653},
                    {0x265F, 0x2660}, {0x2663, 0x2663}, {0x2665, 0x2666}, {0x2668, 0x2668},
                    {0x267B, 0x267B}, {0x267E, 0x267F}, {0x2692, 0x2697}, {0x2699, 0x2699},
                    {0x269B, 0x269C}, {0x26A0, 0x26A1}, {0x26A7, 0x26A7}, {0x26AA, 0x26AB},
                    {0x26B0, 0x26B1}, {0x26BD, 0x26BE}, {0x26C4, 0x26C5}, {0x26C8, 0x26C8},
                    {0x26CE, 0x26CF}, {0x26D1, 0x26D1}, {0x26D3, 0x26D4}, {0x26E9, 0x26EA},
                    {0x26F0, 0x26F5}, {0x26F7, 0x26FA}, {0x26FD, 0x26FD}, {0x2702, 0x2702},
                    {0x2705, 0x2705}, {0x2708, 0x270D}, {0x270F, 0x270F}, {0x2712, 0x2712},
                    {0x2714, 0x2714}, {0x2716, 0x2716}, {0x271D, 0x271D}, {0x2721, 0x2721},
                    {0x2728, 0x2728}, {0x2733, 0x2734}, {0x2744, 0x2744}, {0x2747, 0x2747},
                    {0x274C, 0x274C}, {0x274E, 0x274E}, {0x2753, 0x2755}, {0x2757, 0x2757},
                    {0x2763, 0x2764}, {0x2795, 0x2797}, {0x27A1, 0x27A1}, {0x27B0, 0x27B0},
                    {0x27BF, 0x27BF}, {0x2934, 0x2935}, {0x2B05, 0x2B07}, {0x2B1B, 0x2B1C},
                    {0x2B50, 0x2B50}, {0x2B55, 0x2B55}, {0x3030, 0x3030}, {0x303D, 0x303D},
                    {0x3297, 0x3297}, {0x3299, 0x3299}, {0x1F004, 0x1F004}, {0x1F0CF, 0x1F0CF},
                    {0x1F170, 0x1F171}, {0x1F17E, 0x1F17F}, {0x1F18E, 0x1F18E}, {0x1F191, 0x1F19A},
                    {0x1F1E6, 0x1F1FF}, {0x1F201, 0x1F202}, {0x1F21A, 0x1F21A}, {0x1F22F, 0x1F22F},
                    {0x1F232, 0x1F23A}, {0x1F250, 0x1F251}, {0x1F300, 0x1F321}, {0x1F324, 0x1F393},
                    {0x1F396, 0x1F397}, {0x1F399, 0x1F39B}, {0x1F39E, 0x1F3F0}, {0x1F3F3, 0x1F3F5},
                    {0x1F3F7, 0x1F4FD}, {0x1F4FF, 0x1F53D}, {0x1F549, 0x1F54E}, {0x1F550, 0x1F567},
                    {0x1F56F, 0x1F570}, {0x1F573, 0x1F57A}, {0x1F587, 0x1F587}, {0x1F58A, 0x1F58D},
                    {0x1F590, 0x1F590}, {0x1F595, 0x1F596}, {0x1F5A4, 0x1F5A5}, {0x1F5A8, 0x1F5A8},
                    {0x1F5B1, 0x1F5B2}, {0x1F5BC, 0x1F5BC}, {0x1F5C2, 0x1F5C4}, {0x1F5D1, 0x1F5D3},
                    {0x1F5DC, 0x1F5DE}, {0x1F5E1, 0x1F5E1}, {0x1F5E3, 0x1F5E3}, {0x1F5E8, 0x1F5E8},
                    {0x1F5EF, 0x1F5EF}, {0x1F5F3, 0x1F5F3}, {0x1F5FA, 0x1F64F}, {0x1F680, 0x1F6C5},
                    {0x1F6CB, 0x1F6D2}, {0x1F6D5, 0x1F6D7}, {0x1F6DC, 0x1F6E5}, {0x1F6E9, 0x1F6E9},
                    {0x1F6EB, 0x1F6EC}, {0x1F6F0, 0x1F6F0}, {0x1F6F3, 0x1F6FC}, {0x1F7E0, 0x1F7EB},
                    {0x1F7F0, 0x1F7F0}, {0x1F90C, 0x1F93A}, {0x1F93C, 0x1F945}, {0x1F947, 0x1F9FF},
                    {0x1FA70, 0x1FA7C}, {0x1FA80, 0x1FA88}, {0x1FA90, 0x1FABD}, {0x1FABF, 0x1FAC5},
                    {0x1FACE, 0x1FADB}, {0x1FAE0, 0x1FAE8}, {0x1FAF0, 0x1FAF8}
                };
                for (const auto& r : emojiRanges) {
                    if (unichar >= r.first && unichar <= r.second) {
                        return true;
                    }
                }
                return false;
            }


            """ +
            source[functionEnd..]);
    }

    void BuildSkia()
    {
        VersionInfo.EnsureSkiaCheckoutMatchesVersion(SkiaPath);

        var gnArgs = PrepareNativeBuild();
        foreach (var (key, value) in TargetOs.SkiaGnArgs)
        {
            gnArgs[key] = value;
        }

        var gnFlags = new Dictionary<string, string>();
        var libDir = GetLibDirectory("libskia", Variant.Static);
        var distPath = DistBasePath / libDir;
        var outDir = SkiaPath / "out" / libDir;
        var libExtension = new HashSet<string>(GetLibExtensions(Variant.Static), StringComparer.OrdinalIgnoreCase);

        // disable features we don't need
        gnArgs["skia_use_icu"] = "false";
        gnArgs["skia_use_piex"] = "false";
        gnArgs["skia_use_libgrapheme"] = "true";
        gnArgs["skia_enable_skshaper"] = "true";
        gnArgs["skia_enable_skparagraph"] = "true";
        gnArgs["skia_enable_skunicode"] = "true";
        gnArgs["skia_use_harfbuzz"] = "true";
        gnArgs["skia_pdf_subset_harfbuzz"] = "false";
        gnArgs["skia_enable_pdf"] = "false";
        gnArgs["skia_use_dng_sdk"] = "false";
        gnArgs["skia_use_libjpeg_turbo_decode"] = "false";
        gnArgs["skia_use_libjpeg_turbo_encode"] = "false";
        gnArgs["skia_use_libwebp_decode"] = "false";
        gnArgs["skia_use_libwebp_encode"] = "false";
        gnArgs["skia_use_xps"] = "false";
        gnArgs["skia_use_libavif"] = "false";
        gnArgs["skia_use_libjxl_decode"] = "false";
        gnArgs["skia_enable_vello_shaders"] = "false";

        gnArgs["skia_use_system_expat"] = "false";
        gnArgs["skia_use_system_libjpeg_turbo"] = "false";
        gnArgs["skia_use_system_libpng"] = "false";
        gnArgs["skia_use_system_libwebp"] = "false";
        gnArgs["skia_use_system_zlib"] = "false";
        gnArgs["skia_use_system_harfbuzz"] = "false";

        // alphaSkia renders on raster surfaces only, no GPU backend is needed
        gnArgs["skia_enable_graphite"] = "false";
        gnArgs["skia_enable_ganesh"] = "false";
        gnArgs["skia_use_gl"] = "false";
        gnArgs["skia_use_vulkan"] = "false";
        gnArgs["skia_use_metal"] = "false";

        // only the Android font manager parses XML (fonts.xml)
        gnArgs["skia_use_expat"] = (TargetOs == TargetOperatingSystem.Android).ToString().ToLowerInvariant();

        if (TargetOs == TargetOperatingSystem.Android)
        {
            gnArgs["cpu_features_dir"] =
                (RootDirectory / "externals" / "cpu_features").ToString().Replace('\\', '/');
        }

        GnNinja($"out/{libDir}", "skia", gnArgs, gnFlags, SkiaPath);

        outDir.Copy(distPath, ExistsPolicy.MergeAndOverwrite, null,
            file => !libExtension.Contains(file.Extension));
    }
}