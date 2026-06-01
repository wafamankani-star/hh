def fib(n):
    if (n<0 or int(n)!=n):
        return "not defined"
    elif(n==1 or n==0):
        return n
    else:
        return fib(n-1)+fib(n-2)
n=int(input("enter number"))
for i in range(0,n):
    print(fib(i)," ")