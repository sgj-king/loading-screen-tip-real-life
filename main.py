"""Write one loading screen tip to /output/entry.txt."""

import os

# The joke: folding one shirt "earns" two more overnight, because the
# laundry pile never shrinks — so the loading screen congratulates you
# for merely keeping up. Second person, fake helpfulness, one clean turn.
TIP = "Tip: Fold one shirt, and the laundry pile will reward you by growing two more overnight \u2014 congratulations, you're keeping up."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
