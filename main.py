import os

ENTRY = (
    "At 5:52 you plugged me in, gasped at my lights, then unplugged me for a "
    "phone charger—apparently Christmas runs on 12% battery."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
