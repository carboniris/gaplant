from decman import Module
from decman.plugins import pacman, aur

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
            "micro"
        }
    @aur.packages
    def aur(self):
        return {
            "yay"
            "decman"
        }