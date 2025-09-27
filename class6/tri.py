#given 3 angles of trangle checkk if it is a valid triangle
ang1=int(input("Enter angle1: "))
ang2=int(input("Enter angle2: "))
ang3=int(input("Enter angle3: "))
if ang1+ang2+ang3==180:
    print("triangle")
else:
    print("not")