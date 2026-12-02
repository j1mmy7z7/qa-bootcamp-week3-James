

def sayHello(name="doe"):
    print(f'Hello there , {name}')


def getSum(num1,num2):
    total = num1 + num2
    return total

getsum_2 = lambda num1, num2: num1 + num2


num = getSum(3,4)
print(num)
print(getsum_2(10, 3))
sayHello("john doe")
