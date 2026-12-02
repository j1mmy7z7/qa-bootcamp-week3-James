# create a dictionary
person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30
}

print(person, type(person))
person_2 = dict(first_name='Sara', last_name='Williams')

print(person_2, type(person_2))

# get items
print(person['first_name'])
print(person.get('last_name'))

# add items
person['phone'] = '555-555'

# get keys
print(person.keys())

# get dict items
print(person.items())

# copy dict
person_3 = person.copy()
person_3['city'] = 'Boston'

# remove an item
del(person['age'])
person.pop('phone')

# clear
person.clear()
print(person)

print(len(person_2))

#list of dict
people = [
    {'name': 'user_one', 'age': 20},
    {'name': 'user_two', 'age': 44}
]

print(people)
print(people[1]['name'])
