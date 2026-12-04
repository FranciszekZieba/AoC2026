with open("data.txt") as file:
    a = file.read()

a = a.split("\n")
# because each line is very short we can check for every possible length
# and it won't blow up the computer

def check_repeating(seq, n):
    sub_seq = list(seq[:n])
    for i in range(len(seq)):
        if seq[i] == sub_seq[i%n] or seq[i] == "?":
            continue
        elif sub_seq[i%n] == "?":
            sub_seq[i%n] = seq[i]
            continue
        else:
            return False


    return True

length_of_all = 0

for seq in a:
    n = len(seq)
    for i in range(1, n+1):

        if i == n:
            length_of_all += n
        elif check_repeating(seq, i):
            length_of_all += i
            break
print(length_of_all)

# -- part two --
a1 = "".join(a)

n = len(a1)
length_of_one = 0
for i in range(1, n + 1):

    if i == n:
        length_of_one += n
    elif check_repeating(a1, i):
        length_of_one += i
        break
print(length_of_one)