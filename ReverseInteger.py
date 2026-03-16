

def ReverseInt(n):
    rev = 0
    while(n>0):
        rev = n%10 + rev*10
        n//=10
    return rev


print(ReverseInt(123))