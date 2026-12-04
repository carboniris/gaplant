from decman import Module
from decman.plugins import pacman

class Dev(Module):
    def __init__(self):
        super().__init__(name="dev")
    @pacman.packages
    def pacman(self):
        return {
            "code"
            "qt6-tools"
        }