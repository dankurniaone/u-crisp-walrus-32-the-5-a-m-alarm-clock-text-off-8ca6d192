import os

ENTRY = (
    "5:00. Rent is due: one vertical human by 5:05. "
    "Late fees are paid in sunlight, and I have already collected the curtains."
)


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.endswith(".")
    assert "\n" not in ENTRY and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
