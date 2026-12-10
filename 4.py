with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = [line for line in infile if len(line.rstrip('\n')) > 20]

with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.writelines(lines)
