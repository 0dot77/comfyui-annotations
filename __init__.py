"""
ComfyUI Annotations Extension

A pure annotation/markup overlay system for ComfyUI's node editor.
Draw freehand annotations directly on the canvas without modifying workflow data.

This is a frontend-only extension - no Python nodes are required.
All functionality is implemented in JavaScript and runs in the browser.

Version: 1.0.0
License: MIT
Repository: https://github.com/YOUR_USERNAME/comfyui-annotations
"""

__version__ = "1.0.0"
__author__ = "Your Name"

# Web directory containing the frontend extension
WEB_DIRECTORY = "./web"

# No Python nodes - this is a pure frontend extension
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "WEB_DIRECTORY",
    "__version__",
]
