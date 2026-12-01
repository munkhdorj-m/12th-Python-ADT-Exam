# Stack: 10 elements, TopOfStack = -1 means the stack is empty
Stack = []
for x in range(10):
    Stack.append(-1)
TopOfStack = -1

# Circular queue: 5 elements
Queue = []
for x in range(5):
    Queue.append(-1)
HeadPointer = -1
TailPointer = -1
NumberItems = 0

# Linked list: 10 nodes, each node is [Data, Pointer]
LinkedList = []
for x in range(10):
    LinkedList.append([-1, x + 1])
LinkedList[9][1] = -1
FirstNode = -1
FirstEmpty = 0


# Exercise 1
def Push(Item):
    pass


# Exercise 2
def Pop():
    pass


# Exercise 3
def Enqueue(Data):
    pass


# Exercise 4
def Dequeue():
    pass


# Exercise 5
def Search(Item):
    pass


# Exercise 6
def Delete(Item):
    pass
