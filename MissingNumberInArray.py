

def MissingNumber(arr):
    n = len(arr)+1
    return n * (n + 1) // 2 - sum(arr)

print(MissingNumber([1,2,4,5,6]))



