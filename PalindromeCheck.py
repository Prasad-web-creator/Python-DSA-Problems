
def Palindrome(s):
    return s[::-1].lower() == s.lower()

print(Palindrome("madam"))