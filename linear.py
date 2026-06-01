def LinearSearch(array,element):
    i=0
    while i<len(array):
        if array[i]==element:
            return i
        i=i+1
    return -1
arr=[1,2,3,5]
key=3
pos=LinearSearch(arr,key)
if pos==-1:
    print("the element is not present in the array")
else:
    print("the element is found at ",pos)

import time
import numpy as np
import matplotlib.pyplot as plt
element=[i*1000 for i in range(1,40)]
plt.xlabel("list lenght")
plt.ylabel("time complexity")
t=[]
for n in range(1,40):
    start=time.time()
    LinearSearch(arr,element)
    end=time.time()
    t.append(end-start)
    print("time taken",n,"element",end-start,"seconds")
plt.plot(element,t,marker='o',label="LS")
plt.grid(True)
plt.legend()
plt.show()
