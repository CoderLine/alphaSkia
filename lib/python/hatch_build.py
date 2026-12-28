"""Adds what the targets PythonBuild and PythonPack of the build provide to the wheel."""

import json
import os
from pathlib import Path

from hatchling.builders.hooks.plugin.interface import BuildHookInterface
from hatchling.metadata.plugin.interface import MetadataHookInterface


class VersionInfoHook(MetadataHookInterface):
    def update(self, metadata):
        metadata.update(json.loads(Path(self.root, "version_info.json").read_text(encoding="utf-8")))


class PlatformWheelHook(BuildHookInterface):
    def initialize(self, version, build_data):
        library = Path(os.environ["ALPHASKIA_LIB"])
        build_data["pure_python"] = False
        build_data["tag"] = f"py3-none-{os.environ['ALPHASKIA_WHEEL_TAG']}"
        build_data["force_include"][str(library)] = f"alphaskia/{library.name}"
