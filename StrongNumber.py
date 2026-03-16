


def fact(n):
    res = 1
    for i in range(1,n+1):
        res*=i
    return res

def isStrong(n):
    sum = 0
    temp = n
    while(n>0):
        sum+= fact(n%10)
        n//=10
    return sum == temp

print(isStrong(2))