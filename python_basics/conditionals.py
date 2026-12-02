x = 10
y = 10

if x > y:
    print(f'{x} is greater than {y}')
elif x == y:
    print(f'{x} is equal to {y}')
else:
    print(f'{y} is greater than {x}')

#nested if
if x > 2:
    if x <= 10:
        print(f'{x} is greater than 2 and less than equal to 10')

if x > 10 and x <= 10:
     print(f'{x} is greater than 2 and less than equal to 10')


if x > 10 or x <= 10:
     print(f'{x} is greater than 2 and less than equal to 10')

if not(x == y):
    print(f'{x} is not equal to {y}')


number  = [1,2,3,4,5]
if x in number:
    print(x in number)

if x not in number:
    print(x not in number)

if x is y:
    print(x is y)

if x is not y:
    print(x is not y)
