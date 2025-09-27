#1.func which take 2 nums as input and op as input and return the result

def op(a,b,o='-'):
    if o=='+':
         return a+b
    elif o=='-':
         return a-b
    elif o=='*':
         return a*b
    
print(op(1,2))