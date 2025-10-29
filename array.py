from array import *
from re import A
arr = array('i', [2, 4, 6, 8])
print(arr)
print(type(arr))
#find the element on the index number 2
print(arr[2])
print(arr[0])
print(arr.insert(0, 20))
print(arr)
print(arr.insert(3, 60))
print(arr)
arr.remove(20)
arr.remove(60)
print(arr)
arr[3] = 90
print(arr)
arr[3] = 7
print(arr)

# list 
name = ["Victor","Thomas","Ben","Greg", "False"]
print(name)

# Empty list
list_a = []

# random list 
random_list = ["Victor", 1234, 2.45, "55", "false"]
print(random_list)

# a list can also have another  list as an item. and it iis called a nested list

nested_list = [1, 2, 3, ["hello", "stock"], 4.5]
print(nested_list)
print(nested_list[3][0])

print(random_list + name)

print(nested_list[1])
print(random_list[1:])

print(nested_list[1:3])

print(nested_list)
nested_list[1] = "one"
print(nested_list)

nested_list[2:4] = ["two", True]
print(nested_list)