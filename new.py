# Name Error
def nameError():
    a = 10
    try:
        print(A)
    except NameError as e:
        print("NameError : ", e)
    finally:
        print("Exception handled successfully")
        

# Value Error
def valueError():
    a = "abcdef"
    try:
        print(int(a))
    except ValueError as e:
        print("ValueError : ", e)
    finally:
        print("Exception handled successfully")


# Type Error
def typeError():
    a = 10
    b = "20"
    try:
        print(a / b)
    except TypeError as e:
        print("TypeError : ", e)
    finally:
        print("Exception handled successfully")
        
        
# Index Error
def indexError():   
    list1 = [1, 2, 3]
    try:
        print(list1[10])
    except IndexError as e:
        print("IndexError : ", e)
    finally:
        print("Exception handled successfully")
    
       
# Key Error
def keyError():
    dict1 = {"name": "ram", "age": 12}
    try:
        print(dict1["gender"])
    except KeyError as e:
        print("KeyError :", e)
    finally:
        print("Exception handled successfully")
        

# Zero Division Error
def zeroDivisionError():
    a = 10
    b = 0
    try:
        print(a / b)
    except ZeroDivisionError as e:
        print("ZeroDivisionError : ", e)
    finally:
        print("Exception handled successfully") 
        

#Logical Error
def logicalError():
    a = 10
    b = 20
    try:
        if a > b:
            print("a is greater than b")
        else:
            print("b is greater than a")
    except Exception as e:
        print("LogicalError : ", e)
    finally:
        print("Exception handled successfully")
        

#Module not found error
def moduleNotFoundError():
    try:
        import pandas as pd
    except ModuleNotFoundError as e:
        print("ModuleNotFoundError : ", e)
    finally:
        print("Exception handled successfully")
        

#File not found error
def fileNotFoundError():
    try:
        with open("abc.txt", "r") as f:
            print(f.read())
    except FileNotFoundError as e:
        print("FileNotFoundError : ", e)
    finally:
        print("Exception handled successfully")
        

#Attribute Error
def attributeError():
    try:
        a = 10
        print(a.append(20))
    except AttributeError as e:
        print("AttributeError : ", e)
    finally:
        print("Exception handled successfully")
        
        
nameError()
valueError()
typeError()
indexError()
keyError()
zeroDivisionError()
logicalError()
moduleNotFoundError()
fileNotFoundError()
attributeError()


        

        
        