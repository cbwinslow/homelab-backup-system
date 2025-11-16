"""
Homelab Backup System

A comprehensive backup system for homelab environments with TUI, monitoring, and enterprise features.
"""

__version__ = "0.1.0"
__author__ = "OpenCode"
__email__ = "opencode@example.com"
__license__ = "MIT"

# Import main classes - these will be implemented as we build the system
try:
    from .config import Config, BackupTarget, DestinationConfig
    from .backup_engine import BackupSystem
    from .monitoring import MetricsCollector, Logger
    from .tui import BackupTUI

    __all__ = [
        "BackupSystem",
        "Config",
        "BackupTarget",
        "DestinationConfig",
        "MetricsCollector",
        "Logger",
        "BackupTUI",
    ]
except ImportError:
    # During development, some modules may not be implemented yet
    # This allows the package to be imported for testing
    __all__ = ["__version__", "__author__", "__email__", "__license__"]
