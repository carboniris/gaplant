from decman import Module
from decman.plugins import aur

class Web(Module):
    def __init__(self):
        super().__init__(name="web")
    @aur.packages
    def aur(self):
        return {
            "vesktop"
            "google-chrome"
        }