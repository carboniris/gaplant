import decman
from decman.plugins import aur
from modules.base import Base
from modules.network import Network
from modules.audio import Audio
from modules.graphics import Graphics
from modules.desktop import Desktop
from modules.dev import Dev
from modules.web import Web
from modules.games import Games
from modules.apps import Apps

decman.execution_order = [
    "files",
    "pacman",
    "aur",
    "flatpak",
    "systemd"
]

decman.aur.build_dir = "/var/tmp/decman/build"

decman.modules += [
    Base(),
    Network(),
    Audio(),
    Graphics(),
    Desktop(),
    Web(),
    Dev(),
    Games(),
    Apps()
]
