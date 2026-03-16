

def secondLargest(arr):
    first = float("-inf")
    second = float("-inf")
    for x in arr:
        if x > first:
            second = first
            first = x
        if first > x > second:
            second = x
    return second


print(secondLargest([1,10,2,3,4]))