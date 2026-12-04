from decman import Module
from decman.plugins import pacman

class Graphics(Module):
    def __init__(self):
        super().__init__("graphics")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
            "mesa",
            "vulkan-intel",
            "libva-mesa-driver",
            "mesa-vdpau"
        }