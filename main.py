import os

LINE = "Sorry — one failing call, retried 38,000 times last night: budget gone, but the bug is now extremely well documented."


def write_entry() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    return LINE


if __name__ == "__main__":
    write_entry()
