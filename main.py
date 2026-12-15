import os

TEXT = (
    "5:00. I rang the sun too. It declined, citing your example, "
    "so I promoted myself to morning and you to audience. "
    "Applaud by standing."
)


def main():
    assert 1 <= len(TEXT) <= 140
    assert TEXT.endswith(".") and "  " not in TEXT and "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
