import os

LINE = "Merging agent code nobody read isn't delegation; it's plausible deniability with a green checkmark."


def main():
    assert 1 <= len(LINE) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
