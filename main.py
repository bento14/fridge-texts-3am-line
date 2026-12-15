import os

LINE = "u up? trick question — you're barefoot in my light, eating the guest cheese by the handful again."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
