# sq=[i**2 for i in range(1,51)]
# print(sq)
#
# sq2={}
# for i in range(1,51):
#     sq2[i]=i**2

# print(sq2)
#
sq_dict={num : num**2 for num in range(10)}
print(sq_dict)
#
cities_1=["Hyd","Dubai","Delhi"]
cities_2=["hyd","dubai","delhi"]
upper=[]
lower=[]
for i in cities_1:
    upper.append(i.upper())
    lower.append(i.lower())
print(upper)
print(lower)
#comprehension
upper_1=[i.upper() for i in cities_1]
print(upper_1)
one=[100 for i in range(20)]
print(one)
#
one={i:100 for i in range(20)}
print(one)
#
print([i**2 for i in range(10) if i%2==0])
