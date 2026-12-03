"""Windows path helpers for the bundled Icarus launchers."""

import contextlib
import os
import pathlib
import subprocess


@contextlib.contextmanager
def repository_path(root):
    """Temporarily map a spaced Windows repository path to an unused drive."""
    root = pathlib.Path(root)
    if os.name != "nt" or not any(char.isspace() for char in str(root)):
        yield root
        return

    for letter in "ZYXWVUTSRQPONMLKJIHGFED":
        drive = f"{letter}:"
        if os.path.exists(f"{drive}\\"):
            continue
        mapped = subprocess.run(
            ["subst", drive, str(root)], capture_output=True, text=True
        )
        if mapped.returncode == 0:
            try:
                yield pathlib.Path(f"{drive}\\")
            finally:
                subprocess.run(
                    ["subst", drive, "/d"], capture_output=True, text=True
                )
            return

    raise OSError(
        "Could not create a temporary drive alias for the Windows project path "
        "containing spaces."
    )
