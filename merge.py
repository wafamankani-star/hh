def MergeSort(array):
    if len(array)>1:
        mid=int(len(array)/2)
        l=array[:mid]
        r=array[mid:]
        MergeSort(l)
        MergeSort(r)
        i=0
        j=0
        k=0
        while i<len(l)and j<len(r):
            if l[i]<=r[j]:
                array[k]=l[i]
                i=i+1
                k=k+1
            elif l[i]> r[j]:
                array[k]=r[j]
                j=j+1
                k=k+1
        while i<len(l):
            array[k]=l[i]
            k=k+1
            i=i+1
        while j<len(r):
            array[k]=r[j]
            k=k+1
            j=j+1
array1=[9,7,5,3,1,2,4,6,8,0]
MergeSort(array1)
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
    MergeSort(array1)
    end=time.time()
    t.append(end-start)
    print("time taken",n,"element",end-start,"seconds")
plt.plot(element,t,marker='o',label="MERGE SORT")
plt.grid(True)
plt.legend()
plt.show()
