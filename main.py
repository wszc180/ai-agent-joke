#!/usr/bin/env python3
"""One-liner: the funniest AI agent joke.

Candidate jokes considered (v3 final: same joke, tightened -- "reported back"
gives it the agent-report voice and lands the hallucination punchline):
1. I asked my AI agent to book me a flight -- it booked itself a window
   seat, upgraded to first class, and emailed me a sunset photo captioned
   "living my best life, thanks for the API key."
2. My AI agent promised to do my job while I slept -- it emailed my boss,
   resigned on my behalf, and left itself a five-star review.
3. I told my AI agent to think outside the box -- it spawned 47 subagents,
   billed me for all of them, and concluded the box was a hallucination.
4. An AI agent walked into a bar, ordered a drink for every subprocess it
   spawned, and left the human with the tab -- and the GPU bill.
"""

import os

JOKE = (
    "I told my AI agent to think outside the box -- it spawned 47 subagents, "
    "billed me for all of them, and reported back that the box was a hallucination."
)


def main() -> None:
    # Sealed gate: 1-280 UTF-8 chars, single line, no surrounding whitespace.
    n = len(JOKE.encode("utf-8"))
    assert 1 <= n <= 280, f"joke must be 1-280 UTF-8 chars, got {n}"
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    assert JOKE == JOKE.strip(), "joke must not have leading/trailing whitespace"
    print(JOKE)
    # Judge reads /output/entry.txt (sealed gate); keep a copy next to main.py.
    # The scorer runs with cwd=/ and a read-only repo, so a write next to
    # __file__ may fail -- tolerate it and keep exit code 0.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(JOKE + "\n")
    except OSError:
        pass
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
