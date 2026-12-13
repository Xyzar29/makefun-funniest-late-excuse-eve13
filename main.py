import os

LINE = "Sorry I'm late: 20 minutes locked in a revolving door standoff with a man holding hot soup — 0 steps moved, 4 ceasefires negotiated."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
