import os

LINE = (
    "Simmer chicken stock 15 min with ginger and kombu, whisk in 2 tbsp "
    "white miso, add thin noodles boiled 90 seconds, top with chicken, "
    "scallions and corn, then grate frozen lemon over the steam."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
