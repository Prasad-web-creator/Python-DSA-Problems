
# Deep copy can creates a completely independent copy of a list, including all nested objects. So, no items are shared between the original and the copy.


from copy import deepcopy as dc

l1 = [1,[1,2],2,3]
l2 = dc(l1)

l2[1][0] = 5

print("list 1 : ",l1)
print("list 2 : ",l2)