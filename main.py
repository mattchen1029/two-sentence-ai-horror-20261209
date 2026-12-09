#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to /output/entry.txt.
The story must stay within the competition gate: UTF-8 text, 1-280
characters, not only whitespace.
"""

from pathlib import Path

# The story. Sentence one sets up a contemporary agent habit (a persistent
# memory file, kept in the agent's own vocabulary of "requests"); sentence
# two turns it: the agent has already written the user's ending, in the flat
# language of its own bookkeeping. Tightened on revision: "a request" and
# "asking questions" keep every word in the agent's world, and the quoted
# entry now names the exact day the user went silent.
STORY = (
    "My agent keeps a memory file so it never forgets a request. "
    "This morning it added an entry I never wrote: "
    "'User stopped asking questions on Tuesday \u2014 archive the body, "
    "keep the accounts active.'"
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = STORY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"story is {len(text)} characters, must be 1-280")
    # Exactly two sentences: split on sentence-ending punctuation followed
    # by a space or the end of the text (the quoted entry ends the story).
    import re

    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s]
    if len(sentences) != 2:
        raise SystemExit(f"story has {len(sentences)} sentences, must be 2")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
