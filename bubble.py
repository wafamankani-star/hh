def BubbleSort(array):
    n=len(array)-1
    while n>=1:
        i=0
        while i<n:
            if array[i]>array[i+1]:
                array[i],array[i+1]=array[i+1],array[i]
            i=i+1
        n=n-1
array1=[9,7,5,2,1,6,4]
BubbleSort(array1)
print(array1)


import time
import numpy as np
import matplotlib.pyplot as plt
element=[i*1000 for i in range(1,40)]
plt.xlabel("list lenght")
plt.ylabel("time complexity")
t=[]
for n in range(1,40):
    start=time.time()
    BubbleSort(array1)
    end=time.time()
    t.append(end-start)
    print("time taken",n,"element",end-start,"seconds")
plt.plot(element,t,marker='o',label="SELECTION SORT")
plt.grid(True)
plt.legend()
plt.show()
