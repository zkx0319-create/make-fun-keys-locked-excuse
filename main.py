import os
sentence = "I only meant to nap on the shoe rack for five minutes, but then the cat sat on me and, legally speaking, I was detained."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(sentence)
