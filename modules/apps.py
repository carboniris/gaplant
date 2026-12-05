from decman import Module
from decman.plugins import pacman

class Apps(Module):
    def __init__(self):
        super().__init__("apps")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
	    "krita"
        }
