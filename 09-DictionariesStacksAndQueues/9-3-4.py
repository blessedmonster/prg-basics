import queue
natural_number = int(input("put some number: "))
original_number = natural_number
stack = queue.LifoQueue()

if natural_number == 0:
    stack.put(0)
while natural_number != 0:
    stack.put(natural_number % 2)
    natural_number = natural_number // 2

print(f'natural number {original_number}')
print(f'binary number : ', end="")

while not stack.empty():
    print(stack.get(), end="")