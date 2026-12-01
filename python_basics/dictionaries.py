# Create a dictionary
person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30
}

print(person)

# Get a value
print(person['first_name'])
print(person.get('last_name'))

# Get a value that does not exist
print(person.get('email'))

# Add a new value
person['phone'] = '555-555-5555'
print(person)

# Update an existing value
person['age'] = 31
print(person)

# Get dictionary keys
print(person.keys())

# Get dictionary values
print(person.values())

# Copy a dictionary
person2 = person.copy()
person2['city'] = 'Boston'
print(person2)

# Remove an item using del
del person['age']
print(person)

# Remove an item using pop
person.pop('phone')
print(person)

# Get the dictionary length
print(len(person))

# Clear the dictionary
person.clear()
print(person)

# List of dictionaries
people = [
    {'name': 'Martha', 'age': 30},
    {'name': 'Kevin', 'age': 25}
]

print(people)
print(people[1]['name'])