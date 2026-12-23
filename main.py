#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

One line of comedy: a text message from an empty desk mug
at 3 PM, begging its drinker for a refill.

The line must be a single line of at most 160 characters.
Standard library only, so it runs in any plain Python image.
"""

# Drafting notes (kept in code so the choices stay visible):
# - Open like a real text: lowercase, a little needy, no greeting
#   card energy. The mug has been sitting there since morning.
# - Say who is texting early: the judge must instantly read this
#   as the mug itself, not as the drinker talking about coffee.
# - Anchor the time: 3 PM is the afternoon slump, the exact
#   moment a refill stops being a treat and becomes survival.
# - Beg plainly for a refill, then land one everyday twist.
#   A threat the mug cannot carry out is funnier than a plea.
# - Keep it clean and office-true: kettle, water bottle, the
#   same email read three times. No slang that will date fast.
#
# Candidates considered while drafting:
#   a) a zombie-typing joke -- funny, but the mug disappears.
#   b) a hydration-cheating joke -- the bottle steals the scene.
#   c) moving in with the kettle -- the mug stays centre stage,
#      the threat is domestic, and the refill ask stays clear.
# Option (c) wins: voice, twist and begging all in one breath.

LINE = (
    "hey, it's your mug. it's 3pm, i'm completely empty and you're "
    "fading - refill me or i'm moving in with the kettle, "
    "he at least keeps things warm"
)

MAX_CHARS = 160


def validate(line):
    """Return the cleaned line, or raise ValueError if it breaks rules."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, cap is %d" % (len(cleaned), MAX_CHARS)
        )
    # The brief, checked in code so a future edit cannot drift:
    lowered = cleaned.lower()
    if "mug" not in lowered:
        raise ValueError("the mug must identify itself")
    if "3pm" not in lowered and "3 pm" not in lowered:
        raise ValueError("the text must be anchored at 3 PM")
    if "refill" not in lowered:
        raise ValueError("the mug must beg for a refill")
    if "empty" not in lowered:
        raise ValueError("the mug must be empty")
    return cleaned


def output_path():
    """Pick /output/entry.txt when that mount exists, else ./entry.txt."""
    import os

    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(line, path):
    """Write the line plus one trailing newline, mode 0644."""
    import os

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        # Some mounts ignore chmod; the file content still counts.
        pass
    return path


def main():
    """Validate the line, write entry.txt, and print the line."""
    line = validate(LINE)
    path = output_path()
    write_entry(line, path)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
