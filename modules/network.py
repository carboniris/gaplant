from decman import Module
from decman.plugins import pacman, systemd

class Network(Module):
    def __init__(self):
        super().__init__("network")

    @pacman.packages
    def pacman(self) -> set[str]:
        return {
            "networkmanager",
            "openssh",
            "tailscale",
        }

    @systemd.units
    def systemd(self) -> set[str]:
        return {
            "NetworkManager.service",
            "tailscaled.service"
        }