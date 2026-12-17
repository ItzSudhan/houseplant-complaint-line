"""Write a neglected houseplant's one-line text to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "It's been a week. I've started leaning toward the sink like it owes me money."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
