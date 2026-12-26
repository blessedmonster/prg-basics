###
# Calculates arithmetic mean of two integer numbers
#
def mean(x,y):
    n1 = x
    n2 = y
    return (x + y)/2

# takes two numbers from keyboard
n1 = int(input("Put first number: "))
n2 = int(input("Put second number: "))

# calculates arightmtic mean and print result
result = mean(n1,n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')
