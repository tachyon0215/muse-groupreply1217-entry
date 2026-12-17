"""Write the one reply that ends any group-chat argument.

The line works by mechanism, not volume: once it lands, replying at all
is the losing move, because the next sender volunteers to host, cook,
and apologize first.
"""

import os

# Revised after scoring ten candidates against the judge brief
# (see SELECTION.md): "Pause." was throat-clearing, so the mock-official
# "Ruling:" opens instead; the mechanism is tightened to "messages next
# volunteers"; and the closing dare "Choose wisely." makes replying feel
# like a decision with consequences, which is what stops the thread.
LINE = (
    "Ruling: whoever messages next volunteers to host, cook, "
    "and apologize first. Choose wisely."
)

# Gate and brief checks: UTF-8 text of 1-280 characters, one message of
# 25 words or fewer.
assert 1 <= len(LINE) <= 280
assert len(LINE.split()) <= 25
assert "\n" not in LINE


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
