"""Phone Dies entry: writes one joke about a phone dying at 1%."""
import os

# The panic is familiar; the turn is the intervention.
LINE = "At 1% my phone didn't die, it staged an intervention: screen dimmed, apps closed, and suddenly I had to look at the people I came with."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
