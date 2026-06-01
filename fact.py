def factorial(n):
    if (n<0 or int(n)!=n):
        return "not defined"
    elif(n==1 or n==0):
        return 1
    else:
        return n*factorial(n-1)
f=int(input("enter the number:\n"))
print("factorial of a given number=",factorial(f))