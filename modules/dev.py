from decman import Module, File, Directory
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

    def files(self) -> dict[str, File]:
	    return {
          "/home/iris/.bashrc": File(source_file="./dots/.bashrc", owner="iris")
        }

    def directories(self) -> dict[str, Directory]:
        return {
            "/home/iris/.config/bashrc.d": Directory(source_directory="./dots/bashrc.d", owner="iris")
        }