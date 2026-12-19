import os

EXCUSE = (
    "Sorry, I joined the wrong meeting, took excellent notes, "
    "and only realized when everyone applauded my silence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
