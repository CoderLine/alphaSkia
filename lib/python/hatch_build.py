"""Adds the native library to the wheel and sets the platform tag, both given by the target PythonPack of the build."""

import os
from pathlib import Path

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


class PlatformWheelHook(BuildHookInterface):
    def initialize(self, version, build_data):
        library = Path(os.environ["ALPHASKIA_LIB"])
        build_data["pure_python"] = False
        build_data["tag"] = f"py3-none-{os.environ['ALPHASKIA_WHEEL_TAG']}"
        build_data["force_include"][str(library)] = f"alphaskia/{library.name}"
