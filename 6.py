with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

try:
    a, b, c = map(int, lines[:3])
    result = str(a / b + c)
except ZeroDivisionError:
    result = 'division by 0'
except ValueError:
    result = 'data error'

with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(result)
