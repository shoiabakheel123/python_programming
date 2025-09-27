#create ,access ,update,delete
cities=["va","d","f","i"]
print(type(cities))
print(cities[1])
print(cities[-4])#from last
print(cities[1:])
print(cities[:3])
print(cities[2:4])
print(cities[1::2])
print(cities[::1])
print(cities[::3])
print(cities[::(len(cities)-2)+1])
#----update-----------------------------------------
print(cities)
cities.append('jersey')#one element
cities_2=['jersey','abu dabi']
# cities.append(cities_2)
print(cities)
cities.extend(cities_2)
print(cities)
#----------------------------------------------------
cities.insert(0,'jersey')
print(cities)
#------------Remove----------------------------------
cities.pop(0)
print(cities)
cities.remove('d')
print(cities)
print(cities.count('f'))#noof occurance
print(cities.index('jersey'))#idex value
cities_3=["ny","georgia","London"]
print(cities+cities_3)#like extends func
cities_4=cities+cities_3
print(cities_4[-1][1][0])
print(cities_4[-1])
capitals=[("1","2"),("2","3")]
print(capitals[1])
#list inside list
li=[[1,2],[2,3]]
print(li[0])
print(li[1])
print(li)
cities[0]="now"
print(cities)
temp=cities[0]
cities[0]=cities[1]
cities[1]=temp
print(cities)
