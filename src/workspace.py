# The Elder Scrolls Online (v1.3.4) — Portable Workspace Helper (build cb5af5c2)
import json
import os
import platform

APP_METADATA = {
    "name": "The Elder Scrolls Online",
    "version": "v1.3.4",
    "build_id": "cb5af5c2",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
