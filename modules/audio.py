from decman import Module
from decman.plugins import pacman

class Audio(Module):
    def __init__(self):
        super().__init__("audio")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
            "pipewire",
            "pipewire-audio",
            "pipewire-alsa",
            "pipewire-pulse",
            "pipewire-jack",
            "wireplumber"
        }