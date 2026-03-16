def CountChar(s,char):
    count = 0
    for ch in s:
        if ch==char : count+=1
    return count

print(CountChar("Hello",'l'))