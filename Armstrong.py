

def armstrong(n):
    digit = str(n)
    sum = 0
    pow = len(digit)
    for x in digit:
        sum+= int(x)**pow
    return sum

print(armstrong(123))
    