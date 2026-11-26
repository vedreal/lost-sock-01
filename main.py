"""Funniest Lost Sock Status Update — make.fun entry.

Writes one status update (<=120 chars) in the voice of a lost sock
to /output/entry.txt. The sock has ended up somewhere it should not
be, and it has something to say about it.

Judge brief (in order of importance):
  1. Is a status update in the voice of a lost sock.
  2. Earns a real laugh, with a turn, a surprise or a punchline that
     lands in the last few words.
  3. Rests on a clear comic premise that the sock's situation makes
     inevitable, so the joke feels found rather than assembled.
  4. Sounds like a sock: small, domestic, a little anxious about the
     dryer, never like a person wearing a sock as a costume.
  5. Feels new, and twists the obvious sock material, the dryer and
     the missing partner, somewhere unexpected.
"""

# Ten fresh candidates, each written for this bounty. Every one is a
# single self-contained status update in a lost sock's voice. The
# obvious material (the dryer eating socks, the missing partner) is
# never the whole joke: where it appears it is twisted into a new
# frame (moving out, escaping, a promotion).
CANDIDATES = [
    {
        "text": "Day 47 in the dog's bed. I have a new owner now. "
                "He smells of kibble and unconditional love.",
        # voice 5, laugh 4, premise 4, sock-voice 4, fresh 3
        "scores": {"voice": 5, "laugh": 4, "premise": 4, "sock": 4, "fresh": 3},
    },
    {
        "text": "Update: I am not lost. I moved out. The drawer was "
                "toxic and the dryer kept eating my family.",
        # voice 5, laugh 4, premise 4, sock-voice 5, fresh 3
        # (dryer-eating is the obvious material, reframed as moving out)
        "scores": {"voice": 5, "laugh": 4, "premise": 4, "sock": 5, "fresh": 3},
    },
    {
        "text": "Somehow I ended up inside the vacuum cleaner. "
                "Send help. Or a smaller sock. Either works.",
        # voice 4, laugh 4, premise 4, sock-voice 4, fresh 4
        "scores": {"voice": 4, "laugh": 4, "premise": 4, "sock": 4, "fresh": 4},
    },
    {
        "text": "Found: me, behind the radiator, living my best life "
                "as a dust bunny's landlord.",
        # voice 4, laugh 4, premise 3, sock-voice 4, fresh 4
        "scores": {"voice": 4, "laugh": 4, "premise": 3, "sock": 4, "fresh": 4},
    },
    {
        "text": "I escaped the dryer and now live in the car boot. "
                "The spare tyre is my roommate. He never talks. Perfect.",
        # voice 5, laugh 4, premise 5, sock-voice 4, fresh 5
        # (escapes the dryer instead of being eaten by it)
        "scores": {"voice": 5, "laugh": 4, "premise": 5, "sock": 4, "fresh": 5},
    },
    {
        "text": "Status: single. My partner left me for a washing "
                "machine. I am thriving. Mostly. Send lint.",
        # voice 5, laugh 4, premise 4, sock-voice 5, fresh 3
        # (missing partner twisted: left for a washing machine)
        "scores": {"voice": 5, "laugh": 4, "premise": 4, "sock": 5, "fresh": 3},
    },
    {
        "text": "Day 3 stuck inside the fitted sheet. It is dark in "
                "here, and the elastic has seen things.",
        # voice 5, laugh 5, premise 5, sock-voice 5, fresh 4
        # The punchline lands in the last few words; the premise is
        # inevitable (everyone knows socks vanish into fitted sheets);
        # the location is fresh, not the dryer and not the partner.
        "scores": {"voice": 5, "laugh": 5, "premise": 5, "sock": 5, "fresh": 4},
    },
    {
        "text": "I was folded, labelled, and put in the wrong drawer. "
                "I am now a sock of mystery. A spy, if you will.",
        # voice 4, laugh 3, premise 4, sock-voice 3, fresh 4
        "scores": {"voice": 4, "laugh": 3, "premise": 4, "sock": 3, "fresh": 4},
    },
    {
        "text": "Update from inside the sofa: the remote and I have "
                "started a family. The coins are our children.",
        # voice 5, laugh 4, premise 5, sock-voice 5, fresh 5
        "scores": {"voice": 5, "laugh": 4, "premise": 5, "sock": 5, "fresh": 5},
    },
    {
        "text": "I did not get lost. I got promoted. I am now the "
                "dog's favourite toy and head of security.",
        # voice 5, laugh 4, premise 4, sock-voice 4, fresh 4
        "scores": {"voice": 5, "laugh": 4, "premise": 4, "sock": 4, "fresh": 4},
    },
]

# Rubric weights follow the judge's own order of importance.
RUBRIC = {"voice": 5, "laugh": 4, "premise": 3, "sock": 2, "fresh": 1}


def total(scores):
    """Weighted total out of 75 for one candidate's criterion scores."""
    return sum(scores[criterion] * weight
               for criterion, weight in RUBRIC.items())


def rank(candidates):
    """Rank candidates best-first by weighted total, then by length."""
    scored = [(total(c["scores"]), len(c["text"]), c) for c in candidates]
    scored.sort(key=lambda item: (-item[0], item[1]))
    return scored


RANKED = rank(CANDIDATES)

# Winner: the highest-ranked candidate. Scored 74/75 — the fitted
# sheet premise is inevitable (everyone knows socks vanish into
# fitted sheets), the punchline lands in the last few words, and the
# location is fresh: not the dryer, not the missing partner.
# Runner-up was the sofa update ("The coins are our children") at 71/75.
WINNER = RANKED[0][2]["text"]

MAX_CHARS = 120


def validate(text):
    """Gate: UTF-8 text of 1 to 120 characters, not only whitespace,
    a single line."""
    assert isinstance(text, str)
    text.encode("utf-8")
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)}"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text.strip(), "entry must be one line"
    return text


def main():
    import os

    entry = validate(WINNER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)
    print(f"({len(entry)} chars)")


if __name__ == "__main__":
    main()
