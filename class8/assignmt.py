#write fun which take password as input and it iss a valid password if it follows the below rules
#1.it has to be min 8 chars
#2.it should be a mix of alpha numeric
#3.it should contail atleanst one special char
#it should not have spaces
#Optional: should contail upper and lower
#-----------------------------------------------------------------
##isalpha()--True only when all chars are alphs else false
#isdigit()--true when all the chars are nums, else false
#isalnum()--true when we have atleast one number in string
#-------------------------------------------------------------------
def validate_password(val):
    if(len(val)<8):
        print("invalid count")
    elif(val.isalpha()!=False):
        print("invalid alp")
    elif(val.isdigit()!=False):
        print("invalid digit")
    elif(val.count("@")==0 and val.count("#")==0):
        print("invalid special")
    elif(val.count(" ")>0):
        print("invalid special")
    elif(val.find(" ")>0):
       print("no space")
    else:
        print("valid password")

    
validate_password("Qpassword#1")