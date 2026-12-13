"""Taste of Home: One Line, One Trick — entry writer.

Writes the one-line home-recipe entry to /output/entry.txt when that
directory is available, and always to a local entry.txt beside this file.
Standard library only.
"""

import os
import re

ENTRY = (
    "Cast-iron cornbread: heat skillet till smoking, pour buttermilk "
    "batter in sizzling, bake 425°F 18 min — crisp lacy edges, "
    "honey-butter center, crumbs Uncle Ray calls 'the good gravel.'"
)

MAX_CHARS = 200


def validate(text):
    """Return the text if it is a single line within the character limit."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, limit is %d" % (len(text), MAX_CHARS)
        )
    return text


def check_shape(text):
    """Check the brief's shape: dish, one specific trick, closing beat.

    Returns a dict of the parts found so the caller can report them;
    raises ValueError when a required part is missing.
    """
    dish, sep, rest = text.partition(":")
    if not sep or not dish.strip():
        raise ValueError("entry must name the dish before a colon")
    temperature = re.search(r"\d+°F", rest)
    minutes = re.search(r"\b\d+\s*min\b", rest)
    if not temperature or not minutes:
        raise ValueError("the trick must carry a temperature and a time")
    if "'" not in rest:
        raise ValueError("entry must end on a quoted closing beat")
    return {
        "dish": dish.strip(),
        "temperature": temperature.group(0),
        "minutes": minutes.group(0),
    }


def write_entry(text):
    """Write the entry, preferring /output and falling back to local."""
    line = text + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        pass
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(local_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return local_path


def main():
    text = validate(ENTRY)
    shape = check_shape(text)
    path = write_entry(text)
    print(text)
    print("characters: %d" % len(text))
    print(
        "shape: dish=%r temperature=%s time=%s"
        % (shape["dish"], shape["temperature"], shape["minutes"])
    )
    print("written: %s" % path)


if __name__ == "__main__":
    main()
