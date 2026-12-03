"""One-liner entry: Sell Sunscreen to a Vampire.

The brief asks for a sales line aimed at a vampire. This one works because it gives the vampire a deadline that is social, not mortal: a granddaughter's noon wedding on a Saturday. The buyer is not hiding from the sun; he is trying not to miss the family photo. SPF 100 becomes the price of showing up. The joke lands on the image of a relative bursting into flames mid-vow, which is specific, visual, and warmer than any coffin gag.
"""
import os

LINE = "Your great-great-granddaughter gets married at noon on Saturday — SPF 100, or you're the relative who bursts into flames during the vows."

assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} outside gate 1..199"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
