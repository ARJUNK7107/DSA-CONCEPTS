class Stack:

    def __init__(self):
        self.stack = []

    # Add element
    def push(self, value):
        self.stack.append(value)

    # Remove top element
    def pop(self):
        if self.isEmpty():
            return "Stack is empty"

        return self.stack.pop()

    # View top element
    def peek(self):
        if self.isEmpty():
            return "Stack is empty"

        return self.stack[-1]

    # Check if empty
    def isEmpty(self):
        return len(self.stack) == 0

    # Get stack size
    def size(self):
        return len(self.stack)


# Creating stack
s = Stack()

s.push(10)
s.push(20)
s.push(30)

print("Stack:", s.stack)

print("Top element:", s.peek())

print("Removed:", s.pop())

print("Updated Stack:", s.stack)

print("Stack Size:", s.size())
