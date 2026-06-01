def partition(tempList,low,high):
    i=low-1
    pivot=tempList[high]
    for j in range(low,high):
        if tempList[j]<=pivot:
            i+=1
            tempList[i],tempList[j]=tempList[j],tempList[i]
        tempList[i+1],tempList[high]=tempList[high],tempList[i+1]
        return(i+1)
def quickSort(tempList,low,high):
    if low<high:
        pi=partition(tempList,low,high)
        quickSort(tempList,low,pi-1)
        quickSort(tempList,pi+1,high)
inputList=[4,12,10,38,6]
quickSort(inputList,0,4)
print(inputList)

import time
import numpy as np
import matplotlib.pyplot as plt
element=[i*1000 for i in range(1,40)]
t=[]
for n in range(1,40):
    start=time.time()
    end=time.time()
    t.append(end-start)
    print("time taken",n,"element",end-start,"seconds")
    quickSort(inputList, 0,len(inputList)-1)
plt.xlabel("list lenght")
plt.ylabel("time complexity")
plt.plot(element,t,marker='o',label="quick SORT")
plt.grid(True)
plt.legend()
plt.show()