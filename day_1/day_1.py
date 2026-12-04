with open("data_1.txt", "r", encoding="utf-8") as plik:
    a = plik.read()

from collections import defaultdict
a = a.split("\n")
counter = defaultdict(int)
for id in a:
    counter[id] += 1
item = list(counter.items())
item.sort(key=lambda i: i[1], reverse=True)
print(int(item[0][0])*int(item[1][0])*int(item[2][0]))
print(int(item[-3][0])*int(item[-1][0])*int(item[-2][0]))