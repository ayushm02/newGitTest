#!/usr/bin/env python3
"""
random_thing.py

A small, pointless, delightful script. Run it and it picks a random
"mode" each time: a fortune, a piece of ASCII art, a made-up fact,
or a tiny procedurally generated haiku.
"""

import random


FORTUNES = [
    "A misplaced semicolon will haunt you before sundown.",
    "Your next deploy will go suspiciously smoothly.",
    "Someone, somewhere, is about to `git push --force`. It's not you. Probably.",
    "The bug is not in your code. The bug is in your assumptions.",
    "You will find the missing parenthesis in the last place you look.",
    "A rubber duck will solve your problem before you finish explaining it.",
]

FAKE_FACTS = [
    "Octopi have three hearts, and all of them skip a beat during code review.",
    "The average keyboard has 104 keys and exactly one you've never pressed.",
    "Bananas are berries; tomatoes are not; taxonomy does not care about your feelings.",
    "Wombats produce cube-shaped poop, which is more than most build systems can say.",
    "The first computer bug was an actual moth. The second was a semicolon.",
]

HAIKU_LINES = {
    5: ["Cursor blinks alone", "Coffee's gone cold again", "The tests pass at last",
        "Silent server hums", "Merge conflict appears"],
    7: ["I stare at the stack trace", "Somewhere a cron job fires", "The code compiles, somehow",
        "Nobody remembers why", "Green checkmarks, sweet relief"],
}


def random_ascii_art():
    arts = [
        r"""
      /\_/\
     ( o.o )
      > ^ <
        """,
        r"""
     .--.
    |o_o |
    |:_/ |
   //   \ \
  (|     | )
 /'\_   _/`\
 \___)=(___/
        """,
        r"""
      __
     /  \
    | () |
     \__/
    ~~~~~~
   (random duck)
        """,
    ]
    return random.choice(arts)


def random_haiku():
    return "\n".join([
        random.choice(HAIKU_LINES[5]),
        random.choice(HAIKU_LINES[7]),
        random.choice(HAIKU_LINES[5]),
    ])


def main():
    mode = random.choice(["fortune", "art", "fact", "haiku", "dice"])

    print("=" * 40)
    if mode == "fortune":
        print("🔮 Your fortune:")
        print(random.choice(FORTUNES))
    elif mode == "art":
        print("🎨 Random ASCII art:")
        print(random_ascii_art())
    elif mode == "fact":
        print("📚 A fact (trust it or don't):")
        print(random.choice(FAKE_FACTS))
    elif mode == "haiku":
        print("🍃 A haiku, generated just for you:")
        print(random_haiku())
    elif mode == "dice":
        rolls = [random.randint(1, 6) for _ in range(3)]
        print(f"🎲 You rolled: {rolls} (total: {sum(rolls)})")
    print("=" * 40)


if __name__ == "__main__":
    main()
