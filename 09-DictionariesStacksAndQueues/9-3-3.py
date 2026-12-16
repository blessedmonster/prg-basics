import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}" # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct

def brackets_ok(expression):
    stack = queue.LifoQueue()
    # Map each closing bracket to its matching opening bracket
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        if char in "([{":
            stack.put(char)
        elif char in ")]}":
            # If nothing is open, or the top open bracket doesn't match
            if stack.empty() or stack.get() != pairs[char]:
                return False

    # True only if all opened brackets were closed
    return stack.empty()

for i, expr in enumerate([expression1, expression2, expression3], start=1):
    if brackets_ok(expr):
        print(f"Expression {i}: Brackets OK")
    else:
        print(f"Expression {i}: Brackets NOT correct")