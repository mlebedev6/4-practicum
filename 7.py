with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = [line for line in infile if line.strip() != '100']

with open('input.txt', 'w', encoding='utf-8') as outfile:
    outfile.writelines(lines)
