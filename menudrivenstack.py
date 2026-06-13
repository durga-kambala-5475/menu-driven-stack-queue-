stack = []
def isempty(stack):
    return len(stack) == 0
def push(stack):
    x = int(input("Enter value to store: "))
    stack.append(x)
    print("Pushed", x)
def pop():
    if isempty(stack):
        print("Underflow")
    else:
        x = stack.pop()
        print("Popped", x)
def size():
    print("Size =", len(stack))
def peek(stack):
    if isempty(stack):
        print("Stack is empty")
    else:
        print("Peek is", stack[-1])
while True:
    print("\n----- STACK MENU -----")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Size")
    print("5. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        push(stack)
    elif ch == 2:
        pop()
    elif ch == 3:
        peek(stack)
    elif ch == 4:
        size()
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice")