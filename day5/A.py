from itertools import product

num = "0"

def bksp(n): return n[:-1] if len(n) > 1 else "0"
def octal(n): return oct(int(n))[2:]
def replace(a, b) : return lambda n: n.replace(a,b)
def mult(a): return lambda n: str(int(n) * a)
def append(a): return lambda n: n + a if n != "0" else a
def div(a): return lambda n: str(int(n)//int(a))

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

for perm in perms:
    for label in perm:
        num = buttons[label](num)

    nums.add(int(num))
    num = "0"

print(sum(nums))