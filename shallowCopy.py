
# shallow copy creates a new outer list but the inner objects are shared between orginal and the copy.

l1 = [1,[1,2],2,3]
l2 = l1.copy()

l1[1] = 10

print("list 1 : ",l1)
print("list 2 : ",l2)