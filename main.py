"""Cat's out-of-office auto-reply, written by the cat in charge."""

import os

REPLY = (
    "Out of office: my human is on vacation, so I run the house now. "
    "I will answer after my nap, which ends sometime between "
    "Tuesday and never. \u2014 The Cat"
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REPLY + "\n")
    print(REPLY)


if __name__ == "__main__":
    main()
