marks={"physics":[11,"name"],"maths":48,
       "che":44,"phil":99}
# print(marks)
# marks['french']=98
print(marks)
lang={"Tel":33}
marks.update(lang)
print(marks)
print(marks["physics"][1])
#to get all the keys
print(marks.keys())
#marks.clear()//clears 
print(marks.values())#gives values
print(marks.items())
print(marks.get("Tel"))#to get the value
print(marks)
marks.pop("Tel")#pop operation
print(marks)
#--------------------------------------
#Q.)take user name and password from user and store in dictionary
#store 3 user name and password  in a dictionary manually
dictionory={"user1":1111,"user2":2222,"user3":3333}
user=input("Enter usernmae")
password=input("Enter password")
