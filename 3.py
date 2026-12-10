with open('input.txt', 'r', encoding='utf-8') as infile:
    word = ''.join(line[0] for line in infile if line.strip())

with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(word)
