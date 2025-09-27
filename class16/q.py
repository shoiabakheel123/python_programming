#write withdraw() return availabel bal after withdrawal if withdraw amout is -ve raise value error
#use try except to handle error
def withdraw(amt,bal):
   if amt<0 or amt>bal:
      raise ValueError("invalid amount")      
   else:
      bal=bal-amt
      print("balance is: ",bal)

withdraw(amt=int(input("Enter amt")),bal=1000)
      