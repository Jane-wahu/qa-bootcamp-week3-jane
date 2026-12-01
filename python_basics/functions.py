# Create a function
def say_hello(name):
    print(f'Hello {name}')

# Call the function
say_hello('John')

# Function with a default value
def greet(name='Sam'):
    print(f'Hello {name}')

greet()
greet('John')

# Function with a return value
def get_sum(num1, num2):
    total = num1 + num2
    return total

print(get_sum(3, 4))

# Lambda function
get_sum_lambda = lambda num1, num2: num1 + num2

print(get_sum_lambda(10, 3))