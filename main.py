"""One funny line: the Wi-Fi router's excuse for dropping you.

Revision after blind round 2 (rank 442/4810): the old line lived in
the crowded sad-appliance zone (blinking light, wanting to be heard)
and read as a complaint, not an excuse. This pool is all-new scenes
scored on specificity, voice, twist, and freedom from crowded gags
(no reboot jokes, no orange-light SOS, no hidden-behind-the-TV).
The winner is a concrete household scene whose last three words
reframe who the router works for.
"""

import os

# (line, specificity, voice, twist, uncrowded) -- each scored 1..5
CANDIDATES = [
    ("Sorry I dropped you: your toddler licked my antenna, "
     "whispered 'mine,' and I now answer to a tiny landlord.",
     5, 5, 5, 5),
    ("Sorry, I needed a minute: your smart fridge just told me what "
     "you ate at 2:13 a.m., and even I have limits.", 5, 5, 4, 5),
    ("Sorry, I resigned: you asked me to stream a 4K fireplace to "
     "the room with the actual fireplace, and I refuse to be part "
     "of that.", 5, 4, 5, 5),
    ("Sorry, I quit: every device in this house is 'smart' except "
     "the human who unplugs me to charge his vape.", 4, 5, 5, 4),
    ("Sorry, I panicked: you whispered the password to a dinner "
     "guest like a nuclear code, then taped it to my forehead.",
     5, 4, 5, 4),
    ("I dropped your Zoom call, not the connection -- your boss "
     "had been saying 'quick sync' for 47 minutes and somebody "
     "had to end it.", 5, 4, 5, 3),
    ("I quit mid-download because your printer has been 'offline' "
     "for six years and nobody calls it unreliable.", 4, 5, 5, 3),
    ("Sorry, I left for nine minutes to see if you'd notice me for "
     "something other than buffering -- you did, immediately, "
     "with a shoe.", 4, 5, 4, 4),
    ("Connection withheld, pending an apology to the ethernet "
     "cable you threw away in 2019.", 4, 5, 4, 4),
    ("I dropped at the exact moment you told a client 'this will "
     "only take five minutes,' out of respect for the truth.",
     4, 4, 5, 4),
    ("Blame the microwave: every time you reheat fish at midnight, "
     "I have to choose between your signal and my dignity.",
     5, 4, 4, 4),
    ("Sorry, your Roomba has been ramming my power cord since "
     "March, and today I chose violence back.", 5, 4, 4, 4),
    ("I dropped because you gave the guest password to your "
     "neighbor, his cousin, and a man named Dale who now runs a "
     "crypto mine in his garage.", 5, 4, 4, 4),
    ("Sorry, I saw you open 43 tabs, three banking apps, and your "
     "ex's profile, and decided one of us needed boundaries.",
     5, 4, 4, 3),
    ("I cut out because the baby monitor, doorbell, and fridge "
     "were all gossiping about you, and I refuse to be the only "
     "one working.", 4, 4, 4, 4),
    ("Please hold: I am currently pretending to update so you'll "
     "finally read the book you bought in 2021.", 4, 4, 4, 3),
    ("It wasn't an outage, it was a hostage negotiation: change "
     "my password from your birthday or nobody gets Netflix.",
     4, 5, 4, 3),
    ("I was fine until you named me 'FBI Surveillance Van' and "
     "then acted surprised when I started keeping secrets.",
     4, 4, 4, 2),
    ("Technically I didn't fail; I staged an intervention after "
     "your 400th 'one more episode' turned into sunrise.",
     4, 4, 3, 2),
    ("Sorry, I saw the group chat name you gave me -- 'Wi-Fight "
     "Club' -- and understood the assignment.", 3, 4, 3, 2),
    ("Sorry I dropped you: your Roomba has been headbutting my "
     "power cord since March, and today I filed for divorce.",
     5, 5, 5, 4),
    ("Sorry, I cut out: the fridge, doorbell, and baby monitor "
     "started a group chat about you, and I refused to be the "
     "only one working.", 5, 5, 4, 5),
    ("Sorry I dropped you: you stream a 4K fireplace to the room "
     "with the actual fireplace, and I will not enable this.",
     5, 4, 5, 5),
]


def score(candidate):
    line, spec, voice, twist, uncrowded = candidate
    assert line.strip(), "empty candidate"
    assert "\n" not in line and "\r" not in line, "not single-line"
    assert len(line) <= 200, "over 200 characters"
    return spec + voice + twist + uncrowded


def best_line():
    scored = [(score(c), c[0]) for c in CANDIDATES]
    top = max(s for s, _ in scored)
    winners = [line for s, line in scored if s == top]
    assert len(winners) == 1, "tie at the top; rescore the pool"
    return winners[0]


def write_entry(path="/output/entry.txt"):
    line = best_line()
    assert "\n" not in line and len(line) <= 200
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return line


def main():
    write_entry()


if __name__ == "__main__":
    main()
