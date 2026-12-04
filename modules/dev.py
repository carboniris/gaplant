from decman import Module
from decman.plugins import pacman

class Dev(Module):
    def __init__(self):
        super().__init__("dev")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
            "code",
            "qt6-tools"
        }