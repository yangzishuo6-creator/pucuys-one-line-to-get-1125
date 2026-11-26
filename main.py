# Write the make.fun contest entry.
import os
from pathlib import Path


TEXT = "I closed the missing-child tickets after the children failed to respond."


def main():
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="utf-8", newline="\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
