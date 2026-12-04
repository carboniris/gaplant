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
            "btrfs-progs"
            "snapper"
            "git"
            "micro"
            "sudo"
        }
    @aur.packages
    def aur(self):
        return {
            "yay"
            "decman"
        }
    def files(self):
        return {
            "/etc/fstab": File(source_file="./etc/fstab"),
            "/boot/loader/loader.conf": File(source_file="./boot/loader.conf"),
            "/boot/loader/entries/arch.conf": File(source_file="./boot/arch.conf")
        }