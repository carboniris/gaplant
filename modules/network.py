from decman import Module
from decman.plugins import pacman, systemd

class Network(Module):
    def __init__(self):
        super().__init__(name="network")
    @pacman.packages
    def pacman(self):
        return {
            "networkmanager"
            "openssh"
            "tailscale"
        }
    @systemd.units
    def systemd(self):
        return {
            "NetworkManager.service",
            "tailscaled.service"
        }