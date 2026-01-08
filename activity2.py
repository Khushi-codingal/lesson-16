def cube(number):
    return number*number*number
def divisibility_three(number):
    if number %3 == 0:
        return cube(number)
    else:
        return False
print(divisibility_three(6))
print(divisibility_three(2300))