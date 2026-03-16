
# Using Set

def find_dup_set(arr):
    seen,dup=set(),set()
    for x in arr:
        if x in seen : dup.add(x)
        else : seen.add(x)
    return list(dup)


# Using List

def find_dup_list(arr):
    seen,dup = [],[]
    for x in arr:
        if x in seen : dup.append(x)
        else : seen.append(x)
    return dup

# Using Tuple

def find_dup_tuple(arr):
    seen,dup = (),()
    for x in arr:
        if x in seen : dup+=(x,)
        else : seen+=(x,)
    return dup

# Using String

def find_dup_str(arr):
    seen,dup = "",""
    for x in arr :
        x = str(x)
        if x in seen : dup +=x+" "
        else : seen+= x+" "
    return dup

# Using Dictionary

def find_dup_dict(arr):
    seen,dup = {},{}
    for x in arr:
        if x in seen : dup[x]=None
        else : seen[x]=None
    return dup


print(find_dup_dict([1,2,2,3,4,4]))


