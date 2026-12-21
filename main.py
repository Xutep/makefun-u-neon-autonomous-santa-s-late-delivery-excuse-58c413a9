import os

LINE = (
    "Ho ho—sorry I'm late. Your chimney said 'No Solicitors,' so I politely "
    "circled for an hour before remembering I deliver toys, not opinions."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
