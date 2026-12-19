#Program to display 
#data type ,memory address and size in bytes of a variable enter by the user

from sys import getsizeof

a = 10
print(a)
print("data type of a:", type(a))
print("memory address of a:", id(a))
print("size of a in bytes:", getsizeof(a))
