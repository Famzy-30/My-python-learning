import random


fruits = ['mango', 'banana', 'apple', 'guava']
integer = [22, 43, 673]
decimal = [2.22, 3.5, 4.6]
empty = []
print(type(fruits))
print(type(integer))
integer[0] = 33
print(integer[-1])

state = ['abia', 'osun', 'imo', 'kwara']
print('imo' in state)
print('awka' in state)

states = ['abia', 'osun', 'imo', 'kwara']
for item in states:
    convert = list[item]
    print(convert)


states = ['abia', 'osun', 'imo', 'kwara']
var = range(len(states))
for i in var:
    print(i)
for item in states:
    result = "a" in item
    print(result)

# for x in []:
#     print('this never happens.')
    a = [1, 2, 3]
    b = [4, 5, 6]
    c = a + b
    print(c)

    # sling 
    print(decimal[:])
    print(fruits[2:])

    # to multi-slile
    # integer = [22, 43, 673]
    # integer[:] = [3]
    # print(int)
    # to append
fruits = ['mango', 'banana', 'apple', 'guava']
fruits[2:] = ['avocado']
fruits2 = ['orange', 'berry']
fruits.extend(fruits2)
print(fruits)

# sort
letters = ['d', 'c', 'b', 'a']
letters.sort()
print(letters)
decimal = [8.7, 2.22, 2.221, 2.29,4,3.5,4.5]
decimal.sort()
print(decimal)
# def means definitions 

def addition(value, multiplier):
    integer = value
    result = []
    number = multiplier
    for i in integer:
       result = (i*number)
       print(result)
    #  return output

digits = [1,2,3,4,5,6,7,8,9,10,11,12]
multiple = 2
multiple = 3
multiple = 4
print(addition(digits, multiple))

