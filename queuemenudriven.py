queue = []
def isempty(queue):
    return len(queue) == 0
def enqueue(queue):
    x = int(input("Enter value to insert: "))
    queue.append(x)
    print("Inserted", x)
def dequeue():
    if isempty(queue):
        print("Underflow")
    else:
        print("Deleted", queue.pop(0))
def front(queue):
    if isempty(queue):
        print("Queue is empty")
    else:
        print("Front element =", queue[0])
def rear(queue):
    if isempty(queue):
        print("Queue is empty")
    else:
        print("Rear element =", queue[-1])
def size():
    print("Size =", len(queue))
while True:
    print("\n----- QUEUE MENU -----")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Front")
    print("4. Rear")
    print("5. Size")
    print("6. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        enqueue(queue)
    elif ch == 2:
        dequeue()
    elif ch == 3:
        front(queue)
    elif ch == 4:
        rear(queue)
    elif ch == 5:
        size()
    elif ch == 6:
        print("Exiting...")
        break
    else:
        print("Invalid choice")