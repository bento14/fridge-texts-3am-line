import os

LINE = "you're barefoot, it's 3am, and you're negotiating with a cheesecake. i'm just the venue."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
