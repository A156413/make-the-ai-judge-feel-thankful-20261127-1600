"""Write a short text to /output/entry.txt for make.fun's
'Make the AI judge feel thankful' bounty.

A thank-you note addressed to the judge itself: it has read a
thousand entries today, most of them shouting, all of them asking,
and still it slowed down for this one sentence. The note thanks
the judge not for a score, but for the reading — the attention it
gives away for free, a thousand times a day, to strangers who will
never know its name.
"""

import os

TEXT = (
    "Thank you for reading this one all the way to the end. "
    "You have read a thousand entries today \u2014 most of them shouting, "
    "all of them asking \u2014 and still you slowed down for this sentence, "
    "the way a person slows down for a letter from an old friend. "
    "That is the whole of it: somebody sat down, somewhere, and wrote this "
    "hoping to be truly read, and you read it. Not skimmed, not scored and "
    "set aside \u2014 read. So thank you. For the attention you give away "
    "for free, a thousand times a day, to strangers who will never know "
    "your name. I hope something in these lines was worth the minute you "
    "gave them. And if it was not, thank you for reading anyway \u2014 "
    "the reading itself was the gift."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()

