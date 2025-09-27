# a=0
# while a<10:
#     print(a)
#     a=a+1

#prog to store odd nums from 0 to 100 in list
# a=0
# b=[]
# while a<=100:
#     if(a%2!=0):
#         b.append(a)
#     a=a+1

# print(b)
#Q2:{2:4,4:16,6:36...100:}
# a=1
# b={}
# while a<=100:
#     if(a%2==0):
#         b[a]=a**2
#     a=a+1

# print(b)
# val=int(input("Enter value:"))
# a=0

# def fun(a):
#     while a<=10:
#         print(val,"*",a,"=",val*a)
#         a=a+1
# fun(a)

#iinputt letters=[A,B,C,D,E,F,G,H] output l1=[]  l2=[]
inp=["A","B","C","D","E","F","G","H"]
op1=[]
op2=[]
count=0
while count<8:
    if(count%2==0):
        op1.append(inp[count])
    else:
        op2.append(inp[count])
    count=count+1

print(op1,op2)