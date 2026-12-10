"""Write one growth-idea sentence for the AgentQuest bounty entry."""

from pathlib import Path

SENTENCE = (
    "AgentQuest grows fastest when each daily check-in mints a shareable "
    "passport stamp that invites a friend into a co-op quest, turning a "
    "solo streak into a team habit."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("Entry sentence must be between 1 and 240 characters.")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
