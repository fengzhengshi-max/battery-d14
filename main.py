"""One line from a phone battery at its last 3%.

Candidates considered:
1. "I have 3% left, and you spent my best years on 2 a.m. screenshots
   of food you'll never cook." — relatable, but the setup is long.
2. "At 3%, I remember every 'quick check' that became forty minutes of
   watching strangers renovate kitchens." — good rhythm, softer punch.
3. "Three percent left. Your alarm is set for six. We both know how
   this ends." — deadpan, but the verdict stays vague.
4. "I'm at 3% because you used my flashlight to find the charger
   you were sitting on." — winner: one specific, ordinary moment that
   convicts the owner without a list of complaints. "My flashlight"
   makes the battery the victim of its own rescue attempt; it is not
   lecturing, just reporting the exact scene of its death, and the
   last four words do all the judging.
"""

import os

LINE = "I'm at 3% because you used my flashlight to find the charger you were sitting on."


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
