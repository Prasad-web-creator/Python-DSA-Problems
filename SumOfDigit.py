

def SumOfDigit(num):
    sum = 0
    while num>0:
        sum+=num%10
        num//=10
    return sum

print(SumOfDigit(10423))