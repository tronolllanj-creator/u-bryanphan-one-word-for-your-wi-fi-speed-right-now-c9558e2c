# Grader entrypoint for writing a specific text file to the output directory

import os

TEXT = "Glitch. Raccoon screaming inside a microwave window."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    content = str.join('', [TEXT, chr(10)])
    if not (1 <= len(content) <= 180 and content.strip()):
        raise ValueError("Invalid content")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(path)
    print(len(content))


if __name__ == "__main__":
    main()
