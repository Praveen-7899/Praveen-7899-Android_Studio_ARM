from __future__ import annotations

import platform
from enum import Enum


class OSType(Enum):
    Windows = "Windows"
    Linux = "Linux"
    MacOS = "Darwin"
    Unknown = "Unknown"

    @property
    def is_windows(self) -> bool:
        return self is OSType.Windows

    @property
    def is_linux(self) -> bool:
        return self is OSType.Linux

    @property
    def is_macos(self) -> bool:
        return self is OSType.MacOS

    @property
    def is_unix(self) -> bool:
        return self.is_linux or self.is_macos


def _get_host_os():
    try:
        return OSType(platform.system())
    except ValueError:
        return OSType.Unknown


HOST_OS = _get_host_os()
