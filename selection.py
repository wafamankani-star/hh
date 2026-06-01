def SelectionSort(array):
    i=0
    while i<len(array):
        j=i
        k=i+1
        while k<len(array):
            if array[k]<array[j]:
                j=k
            k=k+1
        array[i],array[j]=array[j],array[i]
        i=i+1
array1=[2,5,6,8,9,1,]
SelectionSort(array1)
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
    SelectionSort(array1)
    end=time.time()
    t.append(end-start)
    print("time taken",n,"element",end-start,"seconds")
plt.plot(element,t,marker='o',label="SELECTION SORT")
plt.grid(True)
plt.legend()
plt.show()
