# Chapter 19: Data Structures in Python

---

### Program 1: A Python program to create a linked list and perform operations on the list.

```python
# A linked list that stores a group of strings
# Create an empty linked list
ll = []

# Add some string type elements to ll
ll.append("America")
ll.append("Japan")
ll.append("India")

# Display the list
print("The existing list =", ll)

choice = 0

# Display menu
while choice < 5:
    print('LINKED LIST OPERATIONS')
    print('1 Add element')
    print('2 Remove element')
    print('3 Replace element')
    print('4 Search for element')
    print('5 Exit')
    choice = int(input('Your choice: '))

    # Perform a task depending on user choice
    if choice == 1:
        element = input('Enter element: ')
        pos = int(input('At what position? '))
        ll.insert(pos, element)

    elif choice == 2:
        try:
            element = input('Enter element: ')
            ll.remove(element)
        except ValueError:
            print('Element not found')

    elif choice == 3:
        element = input('Enter new element: ')
        pos = int(input('At what position? '))
        ll.pop(pos)
        ll.insert(pos, element)

    elif choice == 4:
        element = input('Enter element: ')
        try:
            pos = ll.index(element)
            print('Element found at position:', pos)
        except ValueError:
            print('Element not found')

    else:
        break

    # Display the list elements
    print('List =', ll)
```

**Output:**
```text
C:\>python list.py
The existing list = ['America', 'Japan', 'India']
LINKED LIST OPERATIONS
1 Add element
2 Remove element
3 Replace element
4 Search for element
5 Exit
Your choice: 1
Enter element: Russia
At what position? 1
List = ['America', 'Russia', 'Japan', 'India']
LINKED LIST OPERATIONS
1 Add element
2 Remove element
3 Replace element
4 Search for element
5 Exit
Your choice: 3
Enter new element: China
At what position? 2
List = ['America', 'Russia', 'China', 'India']
LINKED LIST OPERATIONS
1 Add element
2 Remove element
3 Replace element
4 Search for element
5 Exit
Your choice: 5
```

---

### Program 2: A Python program to create a Stack class that can perform some important operations.

```python
# Stack class - Save this as stack.py
class Stack:
    def __init__(self):
        self.st = []

    def isempty(self):
        return self.st == []

    def push(self, element):
        self.st.append(element)

    def pop(self):
        if self.isempty():
            return -1
        else:
            return self.st.pop()

    def peep(self):
        n = len(self.st)
        return self.st[n - 1]

    def search(self, element):
        if self.isempty():
            return -1
        else:
            try:
                n = self.st.index(element)
                return len(self.st) - n
            except ValueError:
                return -2

    def display(self):
        return self.st
```

**Output:**
```text
C:\>python stack.py
C:\>
```

---

### Program 3: A Python program to perform various operations on a stack using the Stack class.

```python
# Using the Stack class of stack.py program
from stack import Stack

# Create empty stack object
s = Stack()

# Display menu
choice = 0
while choice < 5:
    print('STACK OPERATIONS')
    print('1 Push element')
    print('2 Pop element')
    print('3 Peep element')
    print('4 Search for element')
    print('5 Exit')
    choice = int(input('Your choice: '))

    # Perform a task depending on user choice
    if choice == 1:
        element = int(input('Enter element: '))
        s.push(element)

    elif choice == 2:
        element = s.pop()
        if element == -1:
            print('The stack is empty')
        else:
            print('Popped element =', element)

    elif choice == 3:
        element = s.peep()
        print('Topmost element =', element)

    elif choice == 4:
        element = int(input('Enter element: '))
        pos = s.search(element)
        if pos == -1:
            print('The stack is empty')
        elif pos == -2:
            print('Element not found in the stack')
        else:
            print('Element found at position:', pos)

    else:
        break

    # Display the contents of stack object
    print('Stack =', s.display())
```

**Output:**
```text
C:\>python st.py
STACK OPERATIONS
1 Push element
2 Pop element
3 Peep element
4 Search for element
5 Exit
Your choice: 1
Enter element: 10
Stack = [10]
...
Stack = [10, 20, 30, 40, 50]
STACK OPERATIONS
1 Push element
2 Pop element
3 Peep element
4 Search for element
5 Exit
Your choice: 2
Popped element = 50
Stack = [10, 20, 30, 40]
STACK OPERATIONS
1 Push element
2 Pop element
3 Peep element
4 Search for element
5 Exit
Your choice: 3
Topmost element = 40
Stack = [10, 20, 30, 40]
STACK OPERATIONS
1 Push element
2 Pop element
3 Peep element
4 Search for element
5 Exit
Your choice: 4
Enter element: 30
Element found at position: 2
Stack = [10, 20, 30, 40]
```

---

### Program 4: A Python program to create a Queue class using list methods.

```python
# Queue class - Save this as que1.py
class Queue:
    def __init__(self):
        self.qu = []

    def isempty(self):
        return self.qu == []

    def add(self, element):
        self.qu.append(element)

    def delete(self):
        if self.isempty():
            return -1
        else:
            return self.qu.pop(0)

    def search(self, element):
        if self.isempty():
            return -1
        else:
            try:
                n = self.qu.index(element)
                return n + 1
            except ValueError:
                return -2

    def display(self):
        return self.qu
```

---

### Program 5: A Python program to perform some operations on a queue.

```python
# Using the Queue class of que1.py program
from que1 import Queue

# Create empty queue object
q = Queue()

# Display menu
choice = 0
while choice < 4:
    print('QUEUE OPERATIONS')
    print('1 Add element')
    print('2 Delete element')
    print('3 Search for element')
    print('4 Exit')
    choice = int(input('Your choice: '))

    # Perform a task depending on user choice
    if choice == 1:
        element = float(input('Enter element: '))
        q.add(element)

    elif choice == 2:
        element = q.delete()
        if element == -1:
            print('The queue is empty')
        else:
            print('Removed element =', element)

    elif choice == 3:
        element = float(input('Enter element: '))
        pos = q.search(element)
        if pos == -1:
            print('The queue is empty')
        elif pos == -2:
            print('Element not found in the queue')
        else:
            print('Element found at position:', pos)

    else:
        break

    # Display the contents of queue object
    print('Queue =', q.display())
```

**Output:**
```text
C:\>python myqueue.py
QUEUE OPERATIONS
1 Add element
2 Delete element
3 Search for element
4 Exit
Your choice: 1
Enter element: 10.5
Queue = [10.5]
...
Queue = [10.5, 22.5, 30.0, 45.0, 50.75]
QUEUE OPERATIONS
1 Add element
2 Delete element
3 Search for element
4 Exit
Your choice: 3
Enter element: 22.5
Element found at position: 2
Queue = [10.5, 22.5, 30.0, 45.0, 50.75]
QUEUE OPERATIONS
1 Add element
2 Delete element
3 Search for element
4 Exit
Your choice: 2
Removed element = 10.5
Queue = [22.5, 30.0, 45.0, 50.75]
QUEUE OPERATIONS
1 Add element
2 Delete element
3 Search for element
4 Exit
Your choice: 4
```

---

### Program 6: A Python program to create and use deque.

```python
# Deque operations
from collections import deque

# Create an empty deque
d = deque()

choice = 0
while choice < 7:
    print('DEQUE OPERATIONS')
    print('1 Add element at front')
    print('2 Remove element at front')
    print('3 Add element at rear')
    print('4 Remove element at rear')
    print('5 Remove element in the middle')
    print('6 Search for element')
    print('7 Exit')
    choice = int(input('Your choice: '))

    # Perform a task depending on user choice
    if choice == 1:
        element = input('Enter element: ')
        d.appendleft(element)

    elif choice == 2:
        if len(d) == 0:
            print('Deque is empty')
        else:
            d.popleft()

    elif choice == 3:
        element = input('Enter element: ')
        d.append(element)

    elif choice == 4:
        if len(d) == 0:
            print('Deque is empty')
        else:
            d.pop()

    elif choice == 5:
        element = input('Enter element: ')
        try:
            d.remove(element)
        except ValueError:
            print('Element not found')

    elif choice == 6:
        element = input('Enter element: ')
        c = d.count(element)
        print('No of times the element found:', c)

    else:
        break

    # Display the deque elements using for loop
    print('Deque = ', end='')
    for i in d:
        print(i, ' ', end='')
    print()  # Move cursor to next line
```

**Output:**
```text
C:\>python deque.py
DEQUE OPERATIONS
1 Add element at front
2 Remove element at front
3 Add element at rear
4 Remove element at rear
5 Remove element in the middle
6 Search for element
7 Exit
Your choice: 1
Enter element: A
Deque = A  
DEQUE OPERATIONS
1 Add element at front
2 Remove element at front
3 Add element at rear
4 Remove element at rear
5 Remove element in the middle
6 Search for element
7 Exit
Your choice: 1
Enter element: B
Deque = B  A  
DEQUE OPERATIONS
