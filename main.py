"""Write the Letter a Friend Needs After Their First Crypto Mistake entry.

Writes the entry text to /output/entry.txt (gate: UTF-8 text, 1-700 characters).
"""

import os

TEXT = "Hey,\n\nI know that sick, quiet feeling after you hit send — I had it too, refreshing the chart like staring could undo it. It can't, and that's not a verdict on you; it's just your first tuition receipt.\n\nHere's the one lesson I kept: never make a second decision while the first one still hurts. Sleep, write down what happened, and only then touch anything. Panic is a terrible co-pilot, but it gets bored if you don't feed it.\n\nYou haven't ruined anything that matters. You're still here, and now you know something no tutorial could teach you. Coffee's on me — bring the story, I'll bring mine."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
