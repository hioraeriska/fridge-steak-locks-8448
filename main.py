import os

ENTRY = (
    "You blamed me for the missing $90 steak, so I lit your "
    "3:04 a.m. plate for your wife. She changed the locks."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert len(ENTRY.encode("utf-8")) == 108
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
