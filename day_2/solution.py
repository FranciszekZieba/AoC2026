with open("data.txt", "r", encoding="utf-8") as plik:
    a1 = plik.read()
a = "r" + a1
colors = {"r": 0,
          "o": 1,
          "y": 2,
          "g": 3,
          "b": 4,
          "v": 5
          }
distance_sum = 0
for i in range(0, len(a)-1):
    start, end = a[i], a[i+1]
    step = colors[end] - colors[start]
    if step <= 0:
        step = 6+step
    print(step)
    distance_sum += step
print(distance_sum)

# -- part two --
#a = "roygbvroygbvroygbv"
print(len(a1))
def dist(start, end):
    step = colors[end] - colors[start]
    if step <= 0:
        step = 6 + step
    return step

buckets = {"r": 0,
          "o": 0,
          "y": 0,
          "g": 0,
          "b": 0,
          "v": 0
          }
for s in a1:
    buckets[s] += 1

# inside intervals
distance = 0
for k, v in buckets.items():
    if v != 0:
        distance += (v-1)*6
print(distance)
# between intervals

color_set = [x for x, v in buckets.items() if v != 0]

if "r" in color_set:
    distance += 6
    color_set = color_set[1:]

color_set.append("r")
print(color_set)
for i in range(1, len(color_set)):
    c, b = color_set[-i], color_set[-i-1]
    distance += dist(c, b)
print(distance)













