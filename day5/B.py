from itertools import product

def bksp(n): return n[:-1] if len(n) > 1 else "0"
def octal(n): return oct(int(n))[2:]
def replace(a, b) : return lambda n: n.replace(a,b)
def mult(a): return lambda n: str(int(n) * a)
def append(a): return lambda n: n + a if n != "0" else a
def div(a): return lambda n: str(int(n)//int(a))

def press(button, n):
    result = button(n)
    return result if int(result) < 10000 else n

buttons = {
    "[bksp]": bksp,
    "[0->3]" : replace("0","3"),
    "[*6]" : mult(6),
    "[7]" : append("7"),
    "[oct]" : octal,
    "[*8]": mult(8),
    "[1]": append("1"),
    "[1->9]" : replace("1","9"),
    "[/2]": div(2)
}

perms = []
for i in range(1,4):
    perms += product(buttons, repeat=i)
    
nums = set()

seen = set()
todo = ["0"]
while todo:
    n = todo.pop()
    for button in buttons.values():
        next = press(button, n)
        if next not in seen:
            seen.add(next)
            todo.append(next)

print(sum(int(x) for x in seen))