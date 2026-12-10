days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

def to_days(s):
    d, m = map(int, s.split('.'))
    return sum(days[:m - 1]) + d

with open('input.txt', 'r', encoding='utf-8') as f:
    lines = [line.strip() for line in f if line.strip()]

cur = to_days(lines[0])
n = int(lines[1])
res = []

for line in lines[2:2 + n]:
    cell, date = line.split()
    if cur - to_days(date) > 3:
        res.append(cell)

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(res))
