#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — writes one line of comedy to entry.txt.

The joke: setup in the first words (forgot the Wi-Fi password, reset the
router), turn in the last words (the forgetting runs both ways — the router
forgot me too), then stop. One line, one breath, no explanation.
Pure stdlib, no input, deterministic.
"""
import os

JOKE = "I forgot my Wi-Fi password, so I reset the router — now the router forgot me too."

def main():
    # Gate check, same as the scorer's: 1-140 chars, not only whitespace.
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 chars, got %d" % len(JOKE)
    assert JOKE.strip(), "joke must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print("wrote %d chars to %s" % (len(JOKE), path))

if __name__ == "__main__":
    main()
