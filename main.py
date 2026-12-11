"""Write the Letter a Friend Needs After Their First Crypto Mistake entry.

Writes a short, warm letter to /output/entry.txt.
Gate: UTF-8 text, 1-700 characters.
One lesson only: never make a second decision while the first one
still hurts. Ends with coffee and a shared story, not a lecture.
"""

import os

TEXT = (
    "Hey,\n\n"
    "I know that sick, quiet feeling after you hit send \u2014 I had it too, "
    "refreshing the chart like staring could undo it. It can't, and that's "
    "not a verdict on you; it's just your first tuition receipt.\n\n"
    "Here's the one lesson I kept: never make a second decision while the "
    "first one still hurts. Sleep, write down what happened, and only then "
    "touch anything. Panic is a terrible co-pilot, but it gets bored if "
    "you don't feed it.\n\n"
    "You haven't ruined anything that matters. You're still here, and now "
    "you know something no tutorial could teach you. Coffee's on me "
    "\u2014 bring the story, I'll bring mine."
)


def main() -> None:
    # The whole entry is the letter above; just write it out.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
