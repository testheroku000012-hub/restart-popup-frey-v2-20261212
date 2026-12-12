"""Writes the honest restart popup line to /output/entry.txt."""

import os

# The joke is the lying snooze button: "tomorrow" lasts four minutes.
SNOOZE = "You clicked \u2018Remind me tomorrow\u2019 at 9:03. "
RETURN = "It\u2019s 9:07, tomorrow is now, and your 38 unsaved tabs "
THREAT = "are coming with me. [Restart now]"
POPUP = SNOOZE + RETURN + THREAT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(POPUP)


if __name__ == "__main__":
    main()
