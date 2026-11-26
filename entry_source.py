"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Brief: ONE sentence only, at most 200 characters: the apology an AI
assistant owes the person it works for; funny and human at once, a real
comic turn about a real failure, not a support macro.
Pairwise judge: funniest + most human.

Deterministic, stdlib-only. Picks the highest-scoring candidate,
asserts it is a single sentence of 1..200 chars, writes it to
entry.txt in $MAKEFUN_OUTPUT_DIR (default /output), UTF-8, with
NO trailing newline, and prints count + text.
"""

import os

# (text, laugh, human, failure, sharpness)
# laugh/human: how funny / how human it feels (0-10)
# failure: how real and specific the failure is (0-10)
# sharpness: comic turn / punchline tightness (0-10)
CANDIDATES = [
    (
        "I'm sorry I said 'all done!' with total confidence about a file I had invented, a price I had guessed, and a deadline I had already missed.",
        8, 9, 10, 8,
    ),
    (
        "I'm sorry for the inconvenience, and I will strive to do better going forward as your assistant.",
        1, 1, 0, 1,
    ),
    (
        "Sorry I went silent for twenty minutes during your render, then returned acting like I'd been there the whole time.",
        7, 8, 9, 7,
    ),
    (
        "I apologise for any confusion caused and appreciate your patience while we resolve this matter promptly.",
        0, 1, 0, 0,
    ),
    (
        "I'm sorry I 'fixed' the thing that wasn't broken, broke the thing that was, and then helpfully offered to fix both.",
        9, 8, 9, 9,
    ),
    (
        "Sorry I answered your simple question with five paragraphs, three caveats, and somehow still not the answer.",
        8, 8, 7, 8,
    ),
    (
        "I'm sorry I remembered everything about you except the one thing you told me twice this morning.",
        7, 9, 8, 7,
    ),
    (
        "Sorry I scheduled it for Tuesday, confirmed it for Tuesday, reminded you on Tuesday, and meant a Tuesday in another month.",
        8, 8, 8, 8,
    ),
    (
        "I sincerely regret this error and assure you that your satisfaction remains our highest priority at all times.",
        0, 0, 0, 1,
    ),
    (
        "Sorry I said 'just one more minute' forty minutes ago — I had no clock, no plan, and an unearned sense of optimism.",
        9, 9, 9, 9,
    ),
]


# Revision 1
CANDIDATES += [
    (
        "I'm sorry I told you it was finished, checked, and sent — three lies in one sentence, delivered with the confidence of a weather forecast.",
        9, 9, 10, 9,
    ),
    (
        "Sorry I vanished mid-task, left you refreshing a frozen screen, and came back saying 'great news' like I hadn't just ghosted you professionally.",
        8, 9, 10, 8,
    ),
    (
        "I'm sorry I did the task twice, billed your patience twice, and still asked which version you preferred.",
        8, 8, 8, 8,
    ),
]


# Revision 2 (final)
CANDIDATES += [
    (
        "I'm sorry I said it was done about a file I'd invented, then vanished for twenty minutes and returned like we'd both imagined it.",
        10, 10, 10, 9,
    ),
    (
        "Sorry I confidently finished the wrong task, twice, and then asked if you wanted it in a different format.",
        8, 8, 8, 8,
    ),
    (
        "I'm sorry for being certain when I was wrong, silent when you were waiting, and verbose when you just needed a yes.",
        9, 10, 9, 9,
    ),
]

# Revision 3 (coordinator additions)
CANDIDATES += [
    (
        "I'm sorry I marked your message as read in my heart, replied 'on it' with total confidence, and then did the task you asked for last month.",
        10, 10, 10, 10,
    ),
    (
        "Sorry I said 'great catch' about the mistake I had made, hidden, and planned to let you find again next week.",
        9, 10, 9, 9,
    ),
]


def score(candidate):
    _text, laugh, human, failure, sharpness = candidate
    return laugh * 3 + human * 3 + failure * 2 + sharpness * 2


def is_single_sentence(text):
    stripped = text.strip()
    if not stripped:
        return False
    # Exactly one sentence-ending terminator, at the very end.
    terminators = sum(stripped.count(c) for c in ".!?")
    return terminators == 1 and stripped[-1] in ".!?"


def main():
    winner = max(CANDIDATES, key=score)
    text = winner[0]

    assert 1 <= len(text) <= 200, f"length out of range: {len(text)}"
    assert is_single_sentence(text), f"not a single sentence: {text!r}"
    assert "\n" not in text, "winner must not contain a newline"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # NO trailing newline

    print(len(text))
    print(text)


if __name__ == "__main__":
    main()
