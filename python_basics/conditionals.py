# Comparison operators
x = 10
y = 5

# If and else
if x > y:
    print('x is greater than y')
else:
    print('y is greater than or equal to x')

    # If, elif and else
x = 10
y = 10

if x > y:
    print('x is greater than y')
elif x == y:
    print('x is equal to y')
else:
    print('x is less than y')

    # Logical operators
x = 10
y = 5

# and
if x > 2 and x <= 10:
    print('x is greater than 2 and less than or equal to 10')

# or
if x > 2 or x <= 5:
    print('At least one condition is true')

# not
if not x == y:
    print('x is not equal to y')

    # Membership operators
numbers = [1, 2, 3, 4, 5]

# in
if 3 in numbers:
    print('3 is in the list')

# not in
if 6 not in numbers:
    print('6 is not in the list')

# Identity operator
email = None

if email is None:
    print('Email is missing')

if email is not None:
    print('Email is available')