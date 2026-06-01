def InsertionSort(arr):
    for i in range(1,len(arr)):
        key = arr[i]
        j=i-1
        while j>=0 and key<arr[j]:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
array1=[9,5,7,2,6,8,1,3,0]
InsertionSort(array1)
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
    InsertionSort(array1)
    end=time.time()
    t.append(end-start)
    print("time taken",n,"element",end-start,"seconds")
plt.plot(element,t,marker='o',label="insertion SORT")
plt.grid(True)
plt.legend()
plt.show()
