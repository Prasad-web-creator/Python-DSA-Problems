import random

fruits = ["apple","banana","grape"]

def randomFruit(fruits):
    fruit = random.choice(fruits)
    return fruit

randFruit = randomFruit(fruits)

def genFruit(randFruit):
    score = 0
    for i in range(1,len(randFruit)):
        print(randFruit[:i],end=" _"*(len(randFruit)-i))
        print("\n")
        guess = input("Enter next letter : ").lower()
        if guess == randFruit[i]:
            score+=1
            print("Correct!...")
        else : print("Incorrect!...")
    print(randFruit)
    print(f"Your Total Score is {score+1} out of {len(randFruit)}")
    
    
genFruit(randFruit)

            
    
