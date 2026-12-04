from decman import Module, File
from decman.plugins import pacman, aur

class Dev(Module):
    def __init__(self):
        super().__init__(name="dev")
    @pacman.packages
    def pacman(self):
        return {
            "hub"
            "code"
            "qt6-tools"
        }