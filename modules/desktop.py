from decman import Module, File
from decman.plugins import pacman, aur

class Desktop(Module):
    def __init__(self):
        super().__init__(name="desktop")
    @pacman.packages
    def pacman(self):
        return {
            "foot"
            "quickshell"
            "swaync"
            "swayosd"
            "fuzzel"
            "jq"
            "swaylock"
            "swayidle"
            "brightnessctl"
            "playerctl"
            "wl-clipboard"
            "libnotify"
        }
    @aur.packages
    def aur(self):
        return {
            "driftwm"
        }
    def files(self):
        return {
            
        }