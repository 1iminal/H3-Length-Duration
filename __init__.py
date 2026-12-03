"""Top-level package for h3util."""

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "WEB_DIRECTORY",
]

__author__ = """1iminal"""
__email__ = "1im03189@gmail.com"
__version__ = "0.0.1"

from .src.h3_length_duration.nodes import NODE_CLASS_MAPPINGS
from .src.h3_length_duration.nodes import NODE_DISPLAY_NAME_MAPPINGS

WEB_DIRECTORY = "./web"
