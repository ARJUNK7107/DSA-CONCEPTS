# Queues

## Introduction

A Queue is a linear data structure that follows the FIFO (First In, First Out) principle. This means the element inserted first will be removed first.

A real-life example is a ticket booking line. The person who comes first gets the ticket first.

In a Queue, elements are added at the rear and removed from the front.

## Basic Operations

- **Enqueue:** Adds an element to the rear.
- **Dequeue:** Removes an element from the front.
- **Front:** Returns the first element.
- **Rear:** Returns the last element.
- **isEmpty:** Checks whether the Queue is empty.

## Types and Concepts of Queues

1. **Simple Queue:** Elements are inserted at the rear and removed from the front.
2. **Circular Queue:** The last position connects back to the first position to reuse empty spaces.
3. **Deque (Double-Ended Queue):** Allows insertion and deletion from both ends.
4. **Priority Queue:** Elements are processed based on their priority, usually implemented using a heap.

## Applications

- Breadth-First Search (BFS) in graphs.
- CPU and task scheduling.
- Printer job management.
- Handling requests in servers.
- Managing waiting lines.

## Implementations

The following implementations are included in this folder:

1. Simple Queue
2. Circular Queue
3. Priority Queue

## Time Complexity

| Operation | Simple Queue | Priority Queue |
|---|---|---|
| Enqueue | O(1) | O(log n) |
| Dequeue | O(1) | O(log n) |
| Front | O(1) | O(1) |
