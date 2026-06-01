def BinarySearch(array,low,high,key):
    mid=int((low+high)/2)
    if high<low:
        return -1
    if array[mid]<key:
        return BinarySearch(array,mid+1,high,key)
    elif array[mid]>key:
        return BinarySearch(array,low,mid-1,key)
    else:
        return mid
arr=[1,2,3,4,5,6]
low=0
high=len(arr)-1
key=3
pos=BinarySearch(arr,low,high,key)
if pos==-1:
    print("the element is not present in array")
else:
    print("the element is found at",pos)

import time
import numpy as np
import matplotlib.pyplot as plt
element=[i*1000 for i in range(1,40)]
plt.xlabel("list lenght")
plt.ylabel("time complexity")
t=[]
for n in range(1,40):
    #arr=np.random.randint(0,1000,n)         BINARY SEARCH
    start=time.time()
    BinarySearch(arr,low,high,key)
    end=time.time()
    t.append(end-start)
    print("time taken",n,"element",end-start,"seconds")
plt.plot(element,t,marker='o',label="BS")
plt.grid(True)
plt.legend()
plt.show()


#python linearsearch.py