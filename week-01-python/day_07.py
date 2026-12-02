def greet():
    print("Hello Neeraj!")
    print("Welcome to Python.")

greet()

###
def add(a, b):
    result = a + b
    print("Addition:", result)

add(10, 20)
add(50, 30)

###
multiply = lambda a, b: a * b

print(multiply(5, 4))

###

def factorial(n):

    if n == 0 or n == 1:
        return 1

    else:
        return n * factorial(n - 1)


print("Factorial:", factorial(5))

###
