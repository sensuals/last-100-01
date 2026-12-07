import os

ENTRY = "$70 for the clinic tonight, $28 for my son's inhaler and $2 bus fare, because I told him it could wait until payday and he slept sitting up again last night and called it camping so I wouldn't cry."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
