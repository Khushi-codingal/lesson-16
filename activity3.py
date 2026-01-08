def factorial(w):
    if w == 0 or w == 1:
        return 1
    else:
        return w*factorial(w-1)
print("the factorial of 0 is :",factorial(0))
print("the factorial of 1 is :",factorial(1)) 
print("the factorial of 23 is:",factorial(23))       