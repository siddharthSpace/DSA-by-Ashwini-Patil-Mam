queue = []

def enqueue():
    value = int(input("Enter value:"))
    queue.append(value)
    print("Inserted:", value)

def dequeue():
    if not queue:
        print("Queue is empty")
    else:
        print("Removed:",queue.pop(0))

def display():
    print("Queue:", queue)

while T1rue:
    print("1.Enqueue 2.Dequeue 3.Display 4.Exit")
    choice = int(input("Choice:"))

    if choice == 1:
        enqueue()
    elif choice == 2:
        dequeue()
    elif choice == 3:
        display()
    elif choice == 4:
        break
    else:
        print("Invalid choice")
