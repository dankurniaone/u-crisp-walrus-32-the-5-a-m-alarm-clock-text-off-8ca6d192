import os

LINE = "5:00. Your bed just filed for full custody of you. Denied. You're mine till noon, so get up."


def main():
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".") and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
