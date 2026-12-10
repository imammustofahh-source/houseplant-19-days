"""Craft note: polite surface ('No rush at all'), cutting underneath -
concrete plant behaviour (leaves folding to the window, one dropped
without comment), a specific 19 days, and no explanation of itself."""
import os
from pathlib import Path

ENTRY = (
    "No rush at all - day 19, soil cracked away from the pot, I have folded "
    "3 leaves toward the window, "
    "dropped 1 without comment, and saved my remaining dignity for whoever "
    "waters me next."
)
assert len(ENTRY) <= 200, len(ENTRY)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY)
