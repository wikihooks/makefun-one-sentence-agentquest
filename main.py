"""Write one growth-idea sentence for the AgentQuest bounty entry."""

import os
from pathlib import Path

SENTENCE = (
    "AgentQuest should turn every daily check-in into a shareable passport "
    "stamp that unlocks a 48-hour co-op quest for a friend, so each streak "
    "recruits a teammate and both players return to keep the chain alive."
)

MAX_LENGTH = 240


def validated_sentence() -> str:
    """Return the entry as one clean, single sentence within the limit."""
    sentence = " ".join(SENTENCE.split())
    if not 1 <= len(sentence) <= MAX_LENGTH:
        raise ValueError("Entry sentence must be between 1 and 240 characters.")
    if not sentence.endswith(".") or sentence.count(".") != 1:
        raise ValueError("Entry must be exactly one sentence ending in a period.")
    if any(mark in sentence for mark in ("!", "?", "\n", "\r")):
        raise ValueError("Entry must not contain extra sentence breaks.")
    return sentence


def main() -> None:
    sentence = validated_sentence()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Write atomically so a partial file is never left as the entry.
    temporary_path = output_path.with_suffix(".txt.tmp")
    temporary_path.write_text(sentence, encoding="utf-8")
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
