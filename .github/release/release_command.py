"""Run a source release command with the verifier selected by this repository."""
import os
from pathlib import Path


def run(command: str) -> None:
    recipe = Path(__file__).resolve().parent
    os.execvp("mise", [
        "mise", "-C", str(recipe), "exec", "--",
        "env", "-C", os.getcwd(), "chrono-host-release", command,
    ])
