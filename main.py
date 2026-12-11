"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Dear Maya,

Okay, breathe. Yes, you sent it to the wrong network. No, that does not make you "bad at crypto" — it makes you a beginner who just paid the tuition everyone pretends they never paid. I lost my first coins to a token named after a dog, so you are already classier than me.

Here is the one lesson worth keeping: slow is not stupid. Check the address, check the network, send a tiny test first. Boring, I know — but boring is where your money survives.

You are not behind, and you are not done. You are just early in the part where it stings. I will bring coffee; you bring the story. One day this will be funny, and I promise to laugh with you, not at you.

— Sam
"""


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LETTER)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LETTER)
    print(LETTER)
    print(f"[{len(LETTER)} characters -> {path}]")


if __name__ == "__main__":
    main()
