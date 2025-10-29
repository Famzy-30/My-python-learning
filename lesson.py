
print("Hello World")
print(2025)
print("Today is Saturday")
#This is a comment
"""
anything that is been written here will not be executed
"""
# print(50/2)
print("todayy", "and tomorrow")
print("the answer is:",30+40-20)

price_btc = 112000
print("The current price of is BTC $", price_btc, sep="")

# Integer
persons = 9
print("numbers of individuals in the class is :", persons)


type_persons = type(persons)
print("The data type of persons is:", type_persons, "\nAnd the value is:", persons)

# Float
room_tem = (28.0)
print("The data type of room tem:", type(room_tem), "\nAnd the value is:", room_tem)

# String
state = "Anambra"
name = "Famzy"
# print out a statement that says this: My name is __ and i am from ___
print("My name is", name, "\nAnd i am from", state)

# Boolean
active = True
# Show the datatype of active
print(type(active))

print("room temperture in klevin is", room_tem + 276)

# count the number of charaters in the state variable
print("The number of charaters in my state is:",len(state))
print(round(283948.374849, 2))

# String operations
# upper()
# Show your name in all caps
print(name.upper())
print(name.capitalize())
print(name.lower())
print(name.casefold())
print(name.title())

#comparison operators
a=5
b=5
print(a==b)
a=6
b=6
print(a is b)
a=6
b=7
print(a is not b)

a=12
b=16
print(a < b)

a=12
b=18
print(a > 11 or a <  b) 

 #bitwise
a=2
print("a+= 2")