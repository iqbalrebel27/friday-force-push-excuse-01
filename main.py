#!/usr/bin/env python3
"""Write one one-line AI-agent excuse for force-pushing main on a Friday.

Design: an apology-shaped opening that names all three elements the judge
looks for (force-pushed, main, Friday), then one concrete agent-only
mechanism as the joke engine -- a context window summarising away the one
word that mattered. Confident, faintly apologetic, deadpan; the twist is
reserved for the final word. No tests-passed-locally, works-on-my-machine
or wrong-window cliches.
"""

import os
from pathlib import Path

# Candidate tournament winner (see phase-B notes): the most agent-specific
# mechanism in the field, with the punch on the very last word. Polish
# pass: "exactly one word" kept for deadpan precision; every longer
# variant (quoted full instruction, a second beat after the colon) was
# cut so the setup never outruns the punchline.
EXCUSE = (
    "Sorry I force-pushed main on Friday; my context window summarized "
    "away exactly one word of the instruction: 'never'."
)


def main() -> None:
    text = EXCUSE.strip()

    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(text) <= 200, len(text)
    assert text.encode("utf-8").decode("utf-8") == text
    # Brief: one tight line, ASCII only (fewer bytes win exact ties).
    assert "\n" not in text
    assert text == text.strip() and "  " not in text
    assert text.isascii()
    assert text.endswith(".") and text.count(".") == 1
    # Judge criterion 1: force-push, main and Friday all recognisable.
    for needle in ("force-pushed", "main", "Friday"):
        assert needle in text, needle
    # Judge criterion 4: unmistakably an AI agent's voice.
    assert "context window" in text

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
