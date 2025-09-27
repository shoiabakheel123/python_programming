# # IndexError: list index out of range
# cities=["a","b","c"]
# # print(cities[1])

# #ZeroDivisionError: division by zero
# a=10
# b=0
# print(a/b)

# #ValueError: invalid literal for int() with base 10: 'three'
# print(int("three"))

#----------------------------------------------------------------------------------------------------------
#Exception handling
#---------------------------------------------------------------------------------------------------------

mobile_sales=10000
total_sales=0
try:
    total_percent=mobile_sales/total_sales
except:
    print("invalid sales value")
a=int(input("enter val"))
cities=["d","e","w","1"]
try:
    print(cities[a])
except:
    print("not in list")
#-------------------------------------

def cube(n):
    if n<0:
        raise ValueError('input cant be negative!')
    else:
        return n**3

print(cube(int(input("n value: "))))