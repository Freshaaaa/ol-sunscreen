"""One-liner entry: Sell Sunscreen to a Vampire.

The brief asks for a sales line aimed at a vampire. This entry works because it gives the vampire a deadline that is social rather than mortal: a granddaughter's noon wedding on a Saturday. The buyer is not hiding from the sun; he is trying not to miss the family photo. SPF 100 becomes the price of showing up, not the price of surviving. The joke lands on the image of a relative bursting into flames halfway through the vows, which is specific, visual, and warmer than any coffin gag. A family wedding at noon is a fresher stake than fear, and the purchase is driven by love, pride, and embarrassment. The noon timing matters because it is the least forgiving hour for a vampire, which makes the purchase feel urgent rather than optional. A granddaughter's wedding is the one event a vampire cannot skip, so the sunscreen is not a luxury but a ticket to the family.
"""
import os

LINE = "Your great-great-granddaughter gets married at noon on Saturday — SPF 100, or you're the relative who bursts into flames halfway through the vows."

assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} outside gate 1..199"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
