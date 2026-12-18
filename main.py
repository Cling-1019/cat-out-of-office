import os

LINE = 'Out of office: my human is on vacation, so I am in charge. I will reply after my nap, which ends sometime between Tuesday and never. — The Cat'

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
