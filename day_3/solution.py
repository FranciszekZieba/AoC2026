with open("data.txt", "r", encoding="utf-8") as plik:
    a = plik.read()

a = a.split("\n")


x_len = len(a[0])
y_len = len(a)

max_square = min(x_len, y_len)

counter = 0

for sq_size in range(1, max_square):
    for y in range(0, y_len-sq_size):
        for x in range(0, x_len-sq_size):
            if a[y][x] != "#":
                continue
            if a[y][x+sq_size] != "#":
                continue
            if a[y+sq_size][x] != "#":
                continue
            if a[y+sq_size][x+sq_size] != "#":
                continue
            counter += 1

print(counter)

# -- part two --
def inbounds_and_tree(x,y):
    return x_len > x >= 0 and y_len > y >= 0 and a[y][x] == "#"




# count only the "crooked" squares
# (adding to the counter from the first part)

for x in range(x_len-1):
    for y in range(y_len-1):

        if a[y][x] != "#":
            continue

        # the x, y corner is the furthest left corner,
        # the next CCW corner it on the right and down side from the x, y

        for right_shift in range(1, max_square):
            # money_shift if done improperly
            for down_shift in range(1, max_square):

                x2 = x+right_shift
                y2 = y+down_shift
                if not inbounds_and_tree(x2, y2):
                    continue

                x3 = x2 + down_shift
                y3 = y2 - right_shift
                if not inbounds_and_tree(x3,y3):
                    continue

                x4 = x3 - right_shift
                y4 = y3 - down_shift
                if not inbounds_and_tree(x4, y4):
                    continue


                counter += 1
print(counter)