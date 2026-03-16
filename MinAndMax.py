

def MinAndMax(arr):
    min = arr[0]
    max = arr[0]
    for i in range(1,len(arr)-1):
        if arr[i]<min : min = arr[i]
        if arr[i]>max : max = arr[i]
    return min,max

min,max = MinAndMax([1,2,0,9,3,2])
print(min)
print(max)
    
        