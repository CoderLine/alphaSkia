"""Builds the wheel of one platform: adds its native library and sets the platform tag.

ALPHASKIA_TARGET selects the platform. ALPHASKIA_DIST is the folder with the native libraries, laid out like the
output of the native build (libalphaskia-<target>-shared), by default the dist folder of the repository.
"""

import os
from pathlib import Path

from hatchling.builders.hooks.plugin.interface import BuildHookInterface

# The tags state what the libraries need: glibc 2.38 on Linux, macOS 11.
TARGETS = {
    "win-x64": ("libalphaskia.dll", "win_amd64"),
    "win-x86": ("libalphaskia.dll", "win32"),
    "win-arm64": ("libalphaskia.dll", "win_arm64"),
    "linux-x64": ("libalphaskia.so", "manylinux_2_38_x86_64"),
    "linux-x86": ("libalphaskia.so", "manylinux_2_38_i686"),
    "linux-arm": ("libalphaskia.so", "manylinux_2_38_armv7l"),
    "linux-arm64": ("libalphaskia.so", "manylinux_2_38_aarch64"),
    "macos-x64": ("libalphaskia.dylib", "macosx_11_0_x86_64"),
    "macos-arm64": ("libalphaskia.dylib", "macosx_11_0_arm64"),
}


class PlatformWheelHook(BuildHookInterface):
    def initialize(self, version, build_data):
        target = os.environ.get("ALPHASKIA_TARGET")
        if target not in TARGETS:
            raise ValueError(f"Set ALPHASKIA_TARGET to one of {', '.join(TARGETS)}")

        name, platform = TARGETS[target]
        dist = os.environ.get("ALPHASKIA_DIST") or Path(self.root, "..", "..", "dist")
        library = Path(dist, f"libalphaskia-{target}-shared", name).resolve()
        if not library.is_file():
            raise FileNotFoundError(f"Native library not found: {library}")

        build_data["pure_python"] = False
        build_data["tag"] = f"py3-none-{platform}"
        build_data["force_include"][str(library)] = f"alphaskia/{name}"
