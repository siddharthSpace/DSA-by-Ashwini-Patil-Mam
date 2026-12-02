class queue:
    def __init__(self):
        self.values= []  # empty list
    def enqueue(self , x):
        self.values.append(x)   # for adding the items 
    def dequeue(self):
        front = self.values[0]
        self.values = self.values[1:]  # [1:] slices the queue after the 1st items, 
        return front

q1=queue()
q1.enqueue(10)  # enqueue(10) is used to add the items into the list
q1.enqueue(20)
q1.enqueue(30)
print(q1.values)
q1.enqueue(40)
print(q1.values)
print(q1.dequeue())  # dequeue() is used to remove the items from the list
print(q1.values)