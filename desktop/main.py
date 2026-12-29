"""Entry point of the desktop binaries that ``flet build`` produces.

``flet build`` runs a single module from the app directory with ``python -m``
semantics, so it cannot execute the ``tuneview`` package itself: its modules
import each other relatively. This module is what Flet runs; ``[tool.flet]`` in
pyproject.toml has it install the package into the bundle, like a dependency.
"""

from tuneview.app import run

if __name__ == "__main__":
    run()
