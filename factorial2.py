def factorial(x):
    

    if x == 0 or x == 1:
        return 1
    else:
        return x*factorial(x-1)
    
#display result for nothing
print(factorial.__doc__)
print("the factorial is 0:", factorial(0))
print("the factorial is 1:", factorial(1))
print("the factorial is 2:", factorial(4))
print("the factorial is 5:", factorial(5))
print("the factorial is 10:", factorial(10))
