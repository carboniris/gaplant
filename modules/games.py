from decman import Module
from decman.plugins import pacman, flatpak

class Games(Module):
    def __init__(self):
        super().__init__("games")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
            "moonlight-qt"
        }

    @flatpak.packages
    def flatpak(self) -> set[str]:
        return {
            "moe.launcher.the-honkers-railway-launcher"
        }
