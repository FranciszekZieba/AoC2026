import sys
sys.setrecursionlimit(10000)
with open("data.txt") as file:
    a = file.read().split(" ")
def mul(disp, val):
    return disp*val
def add_right(disp, val):
    return disp*10 + val
def divide(disp, val):
    return disp//val
def replace(disp, a, b):
    for i in range(len(str(disp))):
        if (disp//(10**i))%10 == a:
            disp -= a*(10**i)
            disp += b*(10**i)
    return disp
def oct(disp):
    i = 0
    result = 0
    while disp != 0:
        digit = disp%8
        result += digit*(10**i)
        disp //= 8
        i += 1

    return result
def bksp(disp):
    return disp//10

def apply_function(func, display_value, args):
    return func(display_value, *args)
def parse_buttons(input_data):
    functions = []
    for button in input_data:
        if button[1] == "b":
            functions.append((bksp, ()))
        elif button[1] == "o":
            functions.append((oct, ()))
        elif button[1] == "*":
            functions.append((mul, (int(button[2]),)))
        elif button[1] == "/":
            functions.append((divide, (int(button[2]),)))
        elif len(button) == 3:
            functions.append((add_right, (int(button[1]),)))
        else:
            functions.append((replace, (int(button[1]), int(button[-2]))))
    return functions

functions = parse_buttons(a)
print(functions)
results = set()
for f1, args1 in functions:
    for f2, args2 in functions:
        for f3, args3 in functions:
            disp = apply_function(f1, 0, args1)
            disp = apply_function(f2, disp, args2)
            results.add(apply_function(f3, disp, args3))
print(sum(list(results)))
results2 = set([0])
stack = [0]

while stack:
    disp = stack.pop()
    for f1, args1 in functions:
        disp_next = apply_function(f1, disp, args1)
        if disp_next // 10000 == 0 and not disp_next in results2:
            results2.add(disp_next)
            stack.append(disp_next)



print(sum(list(results2)))
