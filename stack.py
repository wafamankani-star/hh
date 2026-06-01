class Stack:
    def __init__(self,msize):
        self.msize=msize
        self.top=-1
        self.list=[]
    def isempty(self):
        if self.top==-1:
            return True
        return False
    def isfull(self):
        if self.top==self.msize-1:
            return True
        return False
    def push(self,value):
        if self.isfull():
            print("stack is full")
        else:
            self.list.append(value)
            self.top+=1
            print(value,"has been inserted")
    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            print(self.list.pop())
            self.top-=1
    def display(self):
        if self.isempty():
            print("stack is empty")
        else:
            print("the content of stack")
            print(self.list)
Stack=Stack(3)           
Stack.pop()
Stack.push(2)
Stack.push(3)
Stack.push(4)
Stack.pop()
Stack.display()
