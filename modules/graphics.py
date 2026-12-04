from decman import Module
from decman.plugins import pacman

class Graphics(Module):
    def __init__(self):
        super().__init__(name="graphics")
    @pacman.packages
    def pacman(self):
        return {
            "mesa"
            "vulkan-intel"
            "libva-mesa-driver"
            "mesa-vdpau"
        }