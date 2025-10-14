from importlib.metadata import version, PackageNotFoundError

# Try new default name first, then fall back for compatibility
for _dist in ("bizyair_comfyui_frontend_package", "comfyui_frontend_package"):
    try:
        __version__ = version(_dist)
        break
    except PackageNotFoundError:
        __version__ = "unknown"
