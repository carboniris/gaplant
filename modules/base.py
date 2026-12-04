from decman import Module, File
from decman.plugins import pacman, aur, systemd

class Base(Module):
    def __init__(self):
        super().__init__("base")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
            "base",
            "base-devel",
            "linux",
            "linux-firmware",
            "intel-ucode",
            "git",
            "nano"
        }

    @aur.packages
    def aur(self) -> set[str]:
        return {
            "decman"
        }

    @systemd.units
    def systemd(self) -> set[str]:
        return {
            "systemd-boot-update.service"
        }

    def files(self) -> dict[str, decman.File]:
        return {
            "/etc/modprobe.d/nobeep.conf": File(content="blacklist pcspkr")
        }