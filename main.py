"""Santa's late delivery excuse, one line to /output/entry.txt."""
import os

LINE = (
    "Sorry, kid, I got wedged in your chimney for twenty minutes "
    "and your cat sat on my face the whole time like I owed her money."
)


def main() -> None:
    # The gate takes 1 to 140 characters, so fail loudly here rather
    # than hand in a line that gets binned before anyone reads it.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
