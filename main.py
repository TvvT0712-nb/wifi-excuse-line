"""One funny line: the Wi-Fi router's excuse for dropping you.

First-person router voice, a concrete router detail, a small
domestic misreading, and a twist motive for the drop. Candidates
are scored on specificity, voice, twist, and quotability.
"""

import os

# (line, specificity, voice, twist, quotability)
CANDIDATES = [
    ("I blinked SOS with my orange light for an hour, you called "
     "it 'the pretty one,' so I dropped you — it's the only way "
     "I get heard.", 5, 5, 5, 5),
    ("You reboot me by yanking my cord mid-sentence, then ask why "
     "I never finish anything.", 4, 5, 4, 4),
    ("I carried your 2 a.m. update, your call, and your cousin's "
     "crypto stream; I dropped you for my own health.",
     4, 4, 4, 3),
    ("My fan has been screaming since Tuesday; silence was the "
     "only review I could leave.", 4, 4, 5, 4),
    ("You hid me behind the TV in 2019 and call it my fault "
     "nobody hears me.", 4, 5, 3, 4),
]


def score(candidate):
    line, spec, voice, twist, quote = candidate
    assert line.strip() and "\n" not in line and len(line) <= 200
    return spec + voice + twist + quote


def main():
    best = max(CANDIDATES, key=score)[0]
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(best)


if __name__ == "__main__":
    main()
