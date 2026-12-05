from decman import Module, File
from decman.plugins import pacman, aur, flatpak, systemd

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
            "nano",
            "flatpak"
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

    @flatpak.packages
    def flatpak(self) -> set[str]:
        return {
            "com.github.tchx84.Flatseal"
        }

    def files(self) -> dict[str, File]:
        return {
            "/etc/modprobe.d/nobeep.conf": File(content="blacklist pcspkr")
        }
