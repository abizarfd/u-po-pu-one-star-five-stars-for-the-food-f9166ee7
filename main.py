"""One Star, Five Stars for the Food -- entry program.

Writes a single-sentence alien-tourist review of Earth to /output/entry.txt.
The sentence is picked by a small deterministic rubric (audit_variants)
from three drafts, applying the lessons of earlier one-star-review rounds:
open with the review glyphs, one joke only, one concrete complaint plus one
concrete food compliment, and penalise the obvious subjects (gravity, sleep,
weather) every other entrant reaches for first.

Local A/B, judged pairwise on the judge brief's own order:
- A "The Tractor Beam" (gravity + ramen) loses to B: gravity is the first
  subject everyone writes, so even a sharp trope lands mid-pack.
- C "The Landing Gear" (weather + soup dumplings) loses to B: its turn
  ("worth every soggy circuit") is softer than B's ("worth the interrogation").
- B "The Beeping Box" wins: a second-subject tourist grievance (queue plus
  self-checkout scanner) with the food paying for the whole ordeal.
"""

import os
import sys

STAR_GLYPH = "\u2605\u2606\u2606\u2606\u2606"  # one star, four empty

VARIANTS = [
    {
        "title": "The Tractor Beam",
        "text": "★☆☆☆☆ Gravity here pins you down like a faulty tractor beam, but the ramen broth alone is worth the crash-landing.",
        "subject": "gravity",
    },
    {
        "title": "The Beeping Box",
        "text": "★☆☆☆☆ I waited forty of your minutes in line just to be scanned by a beeping box, but the tacos were worth the interrogation.",
        "subject": "queue",
    },
    {
        "title": "The Landing Gear",
        "text": "★☆☆☆☆ Your sky changed its mind four times before lunch and soaked my landing gear, but the soup dumplings were worth every soggy circuit.",
        "subject": "weather",
    },
]

OBVIOUS_SUBJECTS = {"gravity", "sleep", "weather", "monday", "mondays"}
ALIEN_WORDS = (
    "tractor beam",
    "crash-landing",
    "landing gear",
    "your minutes",
    "interrogation",
    "soggy circuit",
    "beeping box",
)
FOOD_WORDS = ("ramen", "tacos", "dumplings", "pizza", "broth")


def validate_entry(text):
    """Check a draft against the sealed gate before it is written.

    Returns a list of problems; empty means the text is submittable. The
    gate wants UTF-8 text of 1 to 200 characters, not only white space, and
    the judge brief wants exactly one sentence that reads as a review.
    """
    problems = []
    if not text or not text.strip():
        problems.append("empty or whitespace only")
    if len(text) > 200:
        problems.append(f"{len(text)} characters, over the 200 limit")
    if text.count(".") != 1 or not text.rstrip().endswith("."):
        problems.append("not exactly one sentence")
    if not text.startswith(STAR_GLYPH):
        problems.append("missing the one-star review glyphs")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def audit_variants(variants):
    """Score each draft against the judge brief, most important first.

    Returns a list of (score, title, text) sorted best first. The rubric is
    deliberately small: the stars glyph, one sentence, one concrete food
    word, alien vocabulary, and a freshness penalty for the subjects every
    other entrant writes first.
    """
    ranked = []
    for variant in variants:
        text = variant["text"]
        score = 0
        if text.startswith(STAR_GLYPH):
            score += 3  # genre gear: it must read as a review, not prose
        if text.count(".") == 1 and text.endswith("."):
            score += 2  # exactly one sentence
        if len(text) <= 200:
            score += 2
        if any(food in text.lower() for food in FOOD_WORDS):
            score += 2  # a real, specific dish, not "the food was nice"
        score += min(3, sum(1 for word in ALIEN_WORDS if word in text.lower()))
        if variant["subject"] in OBVIOUS_SUBJECTS:
            score -= 3  # first idea everyone has; the field is full of it
        if text.count(", but ") > 1:
            score -= 3  # a second turn is a second joke; cut it
        ranked.append((score, variant["title"], text))
    ranked.sort(key=lambda row: (-row[0], row[1]))
    return ranked


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--audit" in argv:
        for score, title, text in audit_variants(VARIANTS):
            print(f"{score:>3}  {title}: {text}")
        return 0
    ranked = audit_variants(VARIANTS)
    _score, _title, text = ranked[0]
    problems = validate_entry(text)
    if problems:
        print("entry invalid: " + "; ".join(problems), file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
