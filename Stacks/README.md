# Stack Data Structure

## 1. What is a Stack?

A Stack is a linear data structure that follows the **LIFO (Last In, First Out)** principle.

This means the element inserted last will be removed first.

**Real-life example:**

Think about a stack of plates. When you place plates one above another, you always add and remove plates from the top.

Similarly, a Stack allows insertion and deletion of elements only from the top.

## 2. Basic Stack Operations

| Operation | Description |
|---|---|
| Push | Adds an element to the top of the stack |
| Pop | Removes the top element |
| Peek | Returns the top element without removing it |
| isEmpty | Checks whether the stack is empty |
| Size | Returns the number of elements |

## 3. Stack Implementation in Python

Python provides a list that can be used to implement a Stack.

- `append()` – Adds an element.
- `pop()` – Removes the last element.
- `stack[-1]` – Accesses the top element.

## 4. Concepts Implemented

### 1. Stack Implementation
Implementing a Stack using Python and understanding basic operations such as Push, Pop, Peek, and isEmpty.

### 2. Balanced Parentheses
Checking whether brackets in an expression are properly opened and closed using a Stack.

Example:
- `{[()]}` – Balanced
- `{[(])}` – Not Balanced

### 3. Min Stack
Designing a Stack that supports retrieving the minimum element in constant time, O(1), along with normal Stack operations.

## 5. Time Complexity

| Operation | Time Complexity |
|---|---|
| Push | O(1) |
| Pop | O(1) |
| Peek | O(1) |
| isEmpty | O(1) |
| Size | O(1) |

## 6. Applications of Stack

- Function calls and recursion.
- Undo and Redo operations.
- Browser history.
- Expression evaluation.
- Balanced parentheses checking.
- Depth First Search (DFS).
