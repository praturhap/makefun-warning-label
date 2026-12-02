import os
import sys

LABEL = "Warning: Not to be reasoned with when hungry, tired, or wrong; will deny all three."


def validate(text):
    if "\n" in text or "\r" in text:
        return "must be one line"
    if not text.strip():
        return "empty"
    if not 1 <= len(text) <= 180:
        return "length out of range"
    if len(text.split()) > 25:
        return "more than 25 words"
    return None


def main():
    err = validate(LABEL)
    if err:
        print("invalid entry: " + err, file=sys.stderr)
        sys.exit(1)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(out + "/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
