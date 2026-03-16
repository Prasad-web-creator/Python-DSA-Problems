

def VowelsAndConsonant(str):
    vowels = set("aeiouAEIOU")
    v = c = 0
    for ch in str:
        if ch.isalpha():
            if ch in vowels : v+=1
            else: c+=1
    return v,c

str = "apple is a good for health"
a,b = VowelsAndConsonant(str)
print("No of Vowels is : ",a)
print("No of Consonants is : ",b)