import os
import sys

STEPS = [
    "1. Kill the heat, lift the lid to vent smoky steam, and never stir or scrape.",
    "2. Spoon the clean top rice into a clean bowl, sacrificing a thin buffer over the crust.",
    "3. Cover with a clean towel for 3 minutes to catch steam and smell, then fluff gently and serve.",
]


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = "\n".join(STEPS) + "\n"
    # Self-check against the gate before writing: exactly three numbered
    # steps, UTF-8 text of 1-280 characters.
    assert len(STEPS) == 3
    assert all(step.startswith(f"{n}. ") for n, step in enumerate(STEPS, 1))
    assert 1 <= len(text) <= 280
    text.encode("utf-8")
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
