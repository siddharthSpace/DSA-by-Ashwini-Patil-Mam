class CircularQueue:
    """Fixed-capacity FIFO circular queue using a Python list and modulo wrap-around."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0")
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front

    def enqueue(self, data):
        """Insert an element at the rear of the queue."""
        if self.is_full():
            raise OverflowError("Circular queue is full")

        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity

        self.queue[self.rear] = data

    def dequeue(self):
        """Remove and return the element at the front of the queue."""
        if self.is_empty():
            raise IndexError("Dequeue from an empty circular queue")

        removed_data = self.queue[self.front]
        self.queue[self.front] = None  # Optional: clear reference for garbage collection

        if self.front == self.rear:
            # Queue becomes empty after removing the last element
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        return removed_data

    def peek(self):
        """Return the front element without removing it."""
        if self.is_empty():
            raise IndexError("Peek from an empty circular queue")
        return self.queue[self.front]

    def display(self):
        """Return elements in logical FIFO order from front to rear."""
        if self.is_empty():
            return []

        items = []
        idx = self.front
        while True:
            items.append(self.queue[idx])
            if idx == self.rear:
                break
            idx = (idx + 1) % self.capacity
        return items

    def __len__(self):
        if self.is_empty():
            return 0
        if self.rear >= self.front:
            return self.rear - self.front + 1
        return (self.capacity - self.front) + (self.rear + 1)


# Example usage
if __name__ == "__main__":
    cq = CircularQueue(4)
    cq.enqueue(10)
    cq.enqueue(20)
    cq.enqueue(30)
    print("Queue:", cq.display())          # [10, 20, 30]
    print("Dequeued:", cq.dequeue())       # 10
    cq.enqueue(40)
    cq.enqueue(50)                         # Wraps rear to index 0
    print("Queue after wrap:", cq.display())  # [20, 30, 40, 50]
    print("Is full:", cq.is_full())        # True
    print("Length:", len(cq))              # 4