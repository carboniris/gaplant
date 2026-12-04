from decman import Module
from decman.plugins import flatpak

class Games(Module):
    def __init__(self):
        super().__init__(name="games")
    @flatpak.packages
    def flatpak(self):
        return {
            "moe.launcher.the-honkers-railway-launcher"
        }