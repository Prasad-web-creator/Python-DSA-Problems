
#Using List

stack = [] #Creation

stack.append(5) #Insert
print(stack[-1])
print(len(stack)!=0)

if  len(stack)!=0:
    print(stack)
    stack.pop() #Delete
    if  len(stack)!=0:
        print(stack[-1])
        
        print(stack[-1]) #Access
        
        if stack[-1] == 10 : print("True") #Search
        else : print("False")


print(".............................................")

#Using Deque

from collections import deque

stack1 = deque([1,2,3]) #Creation

print(stack1[-1]) #Access

stack1.append(5) #InsertRight
print(stack1[-1])

stack1.appendleft(5) #InsertLeft
print(stack1[0])

stack1.pop() #DeleteRight
print(stack1[-1])

stack1.popleft() #DeleteLeft
print(stack1[0])


if stack1[-1] == 10 : print("True") #Search
else : print("False")
