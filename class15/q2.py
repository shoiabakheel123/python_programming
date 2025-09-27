#input : [[10,20,30],50,[20,10],[20]]        output  : [10,20,30,50,20,10,20]
inp=[[10,20,30],50,[20,10],[20]]   
op=[]
for i in inp:
    if type(i)==list:
        for j in i:
            op.append(j)
    else:
        op.append(i)
print(op)


id=[1,2,[2,3],4]


s=[]
for i in id:
    if type(i)==int:
            s.append(i)
    else:
         for j in i:
          s.append(j)
print(s)