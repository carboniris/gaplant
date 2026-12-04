from decman import Module, File
from decman.plugins import pacman, aur, systemd

class Base(Module):
    def __init__(self):
        super().__init__(name="base")
    @pacman.packages
    def pacman(self):
        return {
            "base"
            "base-devel"
            "linux"
            "linux-firmware"
            "intel-ucode"
            "git"
            "nano"
        }
    @aur.packages
    def aur(self):
        return {
            "yay"
            "decman"
        }
    @systemd.units
    def systemd(self):
        return {
            "systemd-boot-update.service"
        }
    def files(self):
        return {
            "/etc/modprobe.d/nobeep.conf": File(content="blacklist pcspkr")
        }