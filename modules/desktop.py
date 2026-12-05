from decman import Module
from decman.plugins import pacman, aur

class Desktop(Module):
    def __init__(self):
        super().__init__("desktop")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
            "uwsm",
            "foot",
            "quickshell",
            "swaync",
            "swayosd",
            "fuzzel",
            "jq",
            "swaylock",
            "swayidle",
            "brightnessctl",
            "playerctl",
            "wl-clipboard",
            "libnotify"
        }

    @aur.packages
    def aur(self) -> set[str]:
        return {
            "driftwm"
        }
