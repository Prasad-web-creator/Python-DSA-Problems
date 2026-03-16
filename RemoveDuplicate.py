



def RemoveDupliactes1(arr):
    res = set("")
    for x in arr:
        if not x in res:
            res.add(x)
    return res



    

def gen():
    yield 1
    yield 2

for i in gen():
    print(i)
