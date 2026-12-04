import os

line = "Fixed the retry loop. Cost: the whole month's API budget, gone by 4 a.m. I'm offline until it refills."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
