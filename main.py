import os

LINE = (
    "Ho ho—sorry I'm late. Your chimney said 'No Solicitors,' so I politely "
    "circled for an hour before remembering I deliver toys, not opinions."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
