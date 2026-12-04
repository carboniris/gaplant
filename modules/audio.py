from decman import Module
from decman.plugins import pacman

class Audio(Module):
    def __init__(self):
        super().__init__(name="audio")
    @pacman.packages
    def pacman(self):
        return {
            "pipewire"
            "pipewire-audio"
            "pipewire-alsa"
            "pipewire-pulse"
            "pipewire-jack"
            "wireplumber"
        }