def greet():
    print("Welcome to Python")

greet()

def add(a, b):
    return a + b

result = add(10, 20)
print(result)

def calculate(a, b):

    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication

add_result, sub_result, mul_result = calculate(10, 5)

print(add_result)
print(sub_result)
print(mul_result)