u_loc=(10,15)
d1_loc=(2,5)
d2_loc=(12,18)
def dis(point_1,point_2):
    total_dist=((point_2[0]-point_1[0])**2+((point_2[1]-point_1[1])**2))**0.5
    return total_dist
def driverAssigned(user,d1,d2):
    if(dis(user,d1)<dis(user,d2)):
        print("driver 1")
    else:
        print("driver 2")

driverAssigned(u_loc,d1_loc,d2_loc)
import math
print(math.dist(u_loc,d1_loc))