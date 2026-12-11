import os

TEXT = "Four billion years, and your best trick was naming my craters after men who never once looked up. ★★★☆☆"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
