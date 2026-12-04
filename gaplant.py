import decman
from modules.base import Base
from modules.network import Network
from modules.audio import Audio
from modules.graphics import Graphics
from modules.desktop import Desktop
from modules.dev import Dev
from modules.web import Web
from modules.games import Games

decman.execution_order = [
    "files",
    "pacman",
    "aur",
    "flatpak",
    "systemd"
]

decman.modules += [
    Base(),
    Network(),
    Audio(),
    Graphics(),
    Desktop(),
    Web(),
    Dev(),
    Games()
]