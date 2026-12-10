with open('input.txt', 'r', encoding='utf-8') as f:
    s = [int(x.strip()) for x in f]

feb = 29 if len(s) == 366 else 28
days = [31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

res = []
i = 0

for d in days:
    res.append(str(sum(s[i:i + d]) / d))
    i += d

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(res))
