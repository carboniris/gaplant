from decman import Module
from decman.plugins import aur

class Web(Module):
    def __init__(self):
        super().__init__("web")

    @aur.packages
    def aur(self) -> set[str]:
        return {
            "vesktop",
            "google-chrome"
        }