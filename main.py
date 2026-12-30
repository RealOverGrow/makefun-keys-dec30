import os

# The keys speak for themselves: the spare set, three years under the mat,
# finally came in out of the dirt and took the good chair.
ENTRY = (
    "We are the spare set you hid under the mat for emergencies, and after "
    "three years face-down in the dirt we came inside, locked up, and "
    "claimed the good chair."
)


def main():
    assert ENTRY.isascii()
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")  # one sentence only
    assert 1 <= len(ENTRY) <= 195, len(ENTRY)  # gate: 1-200 characters
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
