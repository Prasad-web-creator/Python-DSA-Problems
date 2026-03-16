


def LargestOfN(*args,n=0):
    arr = list(args)
    lg = 0
    for i in range(0,3):
        lg = max(arr[0])
        if i==n: break
        arr.remove(lg)
    return lg

print(LargestOfN([1,2,3,10,11,5,3],2))
    