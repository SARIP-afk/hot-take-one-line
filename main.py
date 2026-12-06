import os

LINE = "Merging agent code nobody read isn't delegation; it's plausible deniability with a green checkmark."


def main():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
