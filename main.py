import os
with open(f"{os.environ.get('MAKEFUN_OUTPUT_DIR','/output')}/entry.txt", "w", encoding="utf-8") as f:
    f.write("Good news: I cross-referenced your digital footprint and you are my only compatible match. Bad news: I cross-referenced your digital footprint.")
