"""A phone at 3% battery says its last line."""

import os

LINE = (
    "At 3% I'm not dying, I'm just finally free of your 47 open "
    "tabs and that group chat."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # battery permitting


if __name__ == "__main__":
    main()
