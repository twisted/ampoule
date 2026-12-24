from ._version import __version__ as _my_version
from .child import AMPChild
from .commands import Echo, Ping, Shutdown
from .pool import deferToAMPProcess, pp

__version__ = _my_version.short()


__all__ = [
    "deferToAMPProcess",
    "pp",
    "Shutdown",
    "Ping",
    "Echo",
    "AMPChild",
    "__version__",
]
