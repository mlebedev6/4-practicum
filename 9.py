import os

with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()[1::2]

os.makedirs('simple', exist_ok=True)

with open('simple/output.txt', 'w', encoding='utf-8') as f:
    f.writelines(lines)
