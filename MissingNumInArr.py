def MissingNumInArr(arr):
    n = len(arr)+1
    tot = n*(n+1)//2
    return tot-sum(arr)
    
print(MissingNumInArr([1,2,3,4,5]))