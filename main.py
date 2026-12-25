# Grader entrypoint
import os

LINE = "You cranked my dial to six for bagels and forgot to reset me, so enjoy gnawing on your freshly cremated breakfast brick."


def main():
    if not (1 <= len(LINE) <= 160):
        raise ValueError("Line length invalid")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except Exception:
            pass

    print(f"Successfully wrote output to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
