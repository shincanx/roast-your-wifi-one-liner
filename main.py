import os

LINE = "My Wi-Fi drops every time the microwave runs, like the router filed for divorce and the kitchen got custody of the signal."


def main():
    line = LINE.strip()
    if not line or len(line) > 180:
        raise SystemExit("entry line must be 1-180 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
