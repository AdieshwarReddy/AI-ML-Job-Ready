# Chapter 21: Threads in Python (Programs 1–16)

---

### Program 1: A Python program to find the currently running thread in a Python program.

```python
# Every Python program is run by main thread
import threading

print('Let us find the current thread')

# Find the name of the present thread
print('Currently running thread:', threading.current_thread().getName())

# Check if it is main thread or not
if threading.current_thread() == threading.main_thread():
    print('The current thread is the main thread')
else:
    print('The current thread is not main thread')
```

**Output:**
```text
C:\>python th.py
Let us find the current thread
Currently running thread: MainThread
The current thread is the main thread
```

---

### Program 2: A Python program to create a thread and use it to run a function.

```python
# Creating a thread without using a class
from threading import *

# Create a function
def display():
    print('Hello I am running')

# Create a thread and run the function for 5 times
for i in range(5):
    # Create the thread and specify the function as its target
    t = Thread(target=display)
    # Run the thread
    t.start()
```

**Output:**
```text
C:\>python th.py
Hello I am running
Hello I am running
Hello I am running
Hello I am running
Hello I am running
```

---

### Program 3: A Python program to pass arguments to a function and execute it using a thread.

```python
# Creating a thread without using a class v2.0
from threading import *

# Create a function
def display(str):
    print(str)

# Create a thread and run the function for 5 times
for i in range(5):
    t = Thread(target=display, args=('Hello',))
    t.start()
```

**Output:**
```text
C:\>python th.py
Hello
Hello
Hello
Hello
Hello
```

---

### Program 4: A Python program to create a thread by making our class as subclass to `Thread` class.

```python
# Creating our own thread
from threading import Thread

# Create a class as subclass to Thread class
class MyThread(Thread):
    # Override the run() method of Thread class
    def run(self):
        for i in range(1, 6):
            print(i)

# Create an instance of MyThread class
t1 = MyThread()

# Start running the thread t1
t1.start()

# Wait till the thread completes execution
t1.join()
```

**Output:**
```text
C:\>python th.py
1
2
3
4
5
```

---

### Program 5: A Python program to create a thread that accesses the instance variables of a class.

```python
# A thread that accesses the instance variables
from threading import *

# Create a class as subclass to Thread class
class MyThread(Thread):
    # Constructor that calls Thread class constructor
    def __init__(self, str):
        Thread.__init__(self)
        self.str = str

    # Override the run() method of Thread class
    def run(self):
        print(self.str)

# Create an instance of MyThread class and pass the string
t1 = MyThread('Hello')

# Start running the thread t1
t1.start()

# Wait till the thread completes execution
t1.join()
```

**Output:**
```text
C:\>python th.py
Hello
```

---

### Program 6: A Python program to create a thread that acts on the object of a class that is not derived from the `Thread` class.

```python
# Creating a thread without making subclass to Thread class
from threading import *

# Create our own class
class MyThread:
    # A constructor
    def __init__(self, str):
        self.str = str

    # A method
    def display(self, x, y):
        print(self.str)
        print('The args are:', x, y)

# Create an instance to our class and store 'Hello' string
obj = MyThread('Hello')

# Create a thread to run display method of obj
t1 = Thread(target=obj.display, args=(1, 2))

# Run the thread
t1.start()
```

**Output:**
```text
C:\>python th.py
Hello
The args are: 1 2
```

---

### Program 7: A Python program to show single tasking using a thread that prepares tea.

```python
# Single tasking using a single thread
from threading import *
from time import *

# Create our own class
class MyThread:
    # A method that performs 3 tasks one by one
    def prepareTea(self):
        self.task1()
        self.task2()
        self.task3()

    def task1(self):
        print('Boil milk and tea powder for 5 minutes...', end='')
        sleep(5)
        print('Done')

    def task2(self):
        print('Add sugar and boil for 3 minutes...', end='')
        sleep(3)
        print('Done')

    def task3(self):
        print('Filter it and serve...', end='')
        print('Done')

# Create an instance to our class
obj = MyThread()

# Create a thread and run prepareTea method of obj
t = Thread(target=obj.prepareTea)
t.start()
```

**Output:**
```text
C:\>python single.py
Boil milk and tea powder for 5 minutes...Done
Add sugar and boil for 3 minutes...Done
Filter it and serve...Done
```

---

### Program 8: A Python program that performs two tasks using two threads simultaneously.

```python
# Multitasking using two threads
from threading import *
from time import *

class Theatre:
    # Constructor that accepts a string
    def __init__(self, str):
        self.str = str

    # A method that repeats for 5 tickets
    def movieshow(self):
        for i in range(1, 6):
            print(self.str, ':', i)
            sleep(0.1)

# Create two instances to Theatre class
obj1 = Theatre('Cut ticket')
obj2 = Theatre('Show chair')

# Create two threads to run movieshow()
t1 = Thread(target=obj1.movieshow)
t2 = Thread(target=obj2.movieshow)

# Run the threads
t1.start()
t2.start()
```

**Output:**
```text
C:\>python multi.py
Cut ticket : 1
Show chair : 1
Cut ticket : 2
Show chair : 2
Show chair : 3
Cut ticket : 3
Show chair : 4
Cut ticket : 4
Show chair : 5
Cut ticket : 5
```
## Chapter 21: Threads in Python (Programs 9–16)

---

### Program 9: A program where two threads are acting on the same method to allot a berth for the passenger (Race Condition).

```python
# Multitasking using two threads
from threading import *
from time import *

class Railway:
    # Constructor that accepts no. of available berths
    def __init__(self, available):
        self.available = available

    # A method that reserves berth
    def reserve(self, wanted):
        # Display no. of available berths
        print('Available no. of berths =', self.available)

        # If available >= wanted, allot the berth
        if self.available >= wanted:
            # Find the thread name
            name = current_thread().getName()
            # Display berth is allotted for the person
            print('%d berths allotted for %s' % (wanted, name))
            # Make time delay so that the ticket is printed
            sleep(1.5)
            # Decrease the no. of available berths
            self.available -= wanted
        else:
            # If available < wanted, then say sorry
            print('Sorry, no berths to allot')

# Create instance to Railway class
# Specify only one berth is available
obj = Railway(1)

# Create two threads and specify 1 berth is needed
t1 = Thread(target=obj.reserve, args=(1,))
t2 = Thread(target=obj.reserve, args=(1,))

# Give names to the threads
t1.setName('First Person')
t2.setName('Second Person')

# Run the threads
t1.start()
t2.start()
```

**Output:**
```text
C:\>python multi.py
Available no. of berths = 1
1 berths allotted for First Person
Available no. of berths = 1
1 berths allotted for Second Person
```

---

### Program 10: A Python program achieving thread synchronization using locks.

```python
# Thread synchronization using Locks
from threading import *
from time import *

class Railway:
    # Constructor that accepts no. of available berths
    def __init__(self, available):
        self.available = available
        # Create a lock object
        self.l = Lock()

    # A method that reserves berth
    def reserve(self, wanted):
        # Lock the current object
        self.l.acquire()

        # Display no. of available berths
        print('Available no. of berths =', self.available)

        # If available >= wanted, allot the berth
        if self.available >= wanted:
            # Find the thread name
            name = current_thread().getName()
            # Display berth is allotted for the person
            print('%d berths allotted for %s' % (wanted, name))
            # Make time delay so that the ticket is printed
            sleep(1.5)
            # Decrease the no. of available berths
            self.available -= wanted
        else:
            # If available < wanted, then say sorry
            print('Sorry, no berths to allot')

        # Task is completed, release the lock
        self.l.release()

# Create instance to Railway class
# Specify only one berth is available
obj = Railway(1)

# Create two threads and specify 1 berth is needed
t1 = Thread(target=obj.reserve, args=(1,))
t2 = Thread(target=obj.reserve, args=(1,))

# Give names to the threads
t1.setName('First Person')
t2.setName('Second Person')

# Run the threads
t1.start()
t2.start()
```

**Output:**
```text
C:\>python multi.py
Available no. of berths = 1
1 berths allotted for First Person
Available no. of berths = 0
Sorry, no berths to allot
```

---

### Program 11: A Python program to show deadlock of threads due to locks on objects.

```python
# Deadlock of threads
from threading import *

# Take two locks
l1 = Lock()
l2 = Lock()

# Create a function for booking a ticket
def bookticket():
    l1.acquire()
    print('Bookticket locked train')
    print('Bookticket wants to lock on compartment')
    l2.acquire()
    print('Bookticket locked compartment')
    l2.release()
    l1.release()
    print('Booking ticket done...')

# Create a function for cancelling a ticket
def cancelticket():
    l2.acquire()
    print('Cancelticket locked compartment')
    print('Cancelticket wants to lock on train')
    l1.acquire()
    print('Cancelticket locked train')
    l1.release()
    l2.release()
    print('Cancellation of ticket is done...')

# Create two threads and run them
t1 = Thread(target=bookticket)
t2 = Thread(target=cancelticket)

t1.start()
t2.start()
```

**Output:**
```text
C:\>python deadlock.py
Bookticket locked train
Bookticket wants to lock on compartment
Cancelticket locked compartment
Cancelticket wants to lock on train
```

---

### Program 12: A Python program with good logic to avoid deadlocks.

```python
# Solution for deadlock of threads
from threading import *

# Take two locks
l1 = Lock()
l2 = Lock()

# Create a function for booking a ticket
def bookticket():
    l1.acquire()
    print('Bookticket locked train')
    print('Bookticket wants to lock on compartment')
    l2.acquire()
    print('Bookticket locked compartment')
    l2.release()
    l1.release()
    print('Booking ticket done...')

# Create a function for cancelling a ticket
def cancelticket():
    l1.acquire()
    print('Cancelticket locked compartment')
    print('Cancelticket wants to lock on train')
    l2.acquire()
    print('Cancelticket locked train')
    l2.release()
    l1.release()
    print('Cancellation of ticket is done...')

# Create two threads and run them
t1 = Thread(target=bookticket)
t2 = Thread(target=cancelticket)

t1.start()
t2.start()
```

**Output:**
```text
C:\>python deadlock.py
Bookticket locked train
Bookticket wants to lock on compartment
Bookticket locked compartment
Booking ticket done...
Cancelticket locked compartment
Cancelticket wants to lock on train
Cancelticket locked train
Cancellation of ticket is done...
```

---

### Program 13: A Python program where Producer and Consumer threads communicate with each other through a boolean type variable.

```python
# Thread communication
from threading import *
from time import *

# Create Producer class
class Producer:
    def __init__(self):
        self.lst = []
        self.dataprodover = False

    def produce(self):
        # Create 1 to 10 items and add to the list
        for i in range(1, 11):
            self.lst.append(i)
            sleep(1)
            print('Item produced...')
        # Inform the consumer that the data production is completed
        self.dataprodover = True

# Create Consumer class
class Consumer:
    def __init__(self, prod):
        self.prod = prod

    def consume(self):
        # Sleep for 100 ms as long as dataprodover is False
        while self.prod.dataprodover == False:
            sleep(0.1)
        # Display the content of list when data production is over
        print(self.prod.lst)

# Create Producer object
p = Producer()

# Create Consumer object and pass Producer object
c = Consumer(p)

# Create producer and consumer threads
t1 = Thread(target=p.produce)
t2 = Thread(target=c.consume)

# Run the threads
t1.start()
t2.start()
```

**Output:**
```text
C:\>python commu1.py
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

> **Note:** The first 10 lines in the output are displayed by the `Producer` thread, and the final list is displayed by the `Consumer` thread once `dataprodover` becomes `True`.

---

### Program 14: A Python program where thread communication is done through `notify()` and `wait()` methods of `Condition` object.

```python
# Thread communication using Condition object
from threading import *
from time import *

# Create Producer class
class Producer:
    def __init__(self):
        self.lst = []
        self.cv = Condition()

    def produce(self):
        # Lock the condition object
        self.cv.acquire()
        # Create 1 to 10 items and add to the list
        for i in range(1, 11):
            self.lst.append(i)
            sleep(1)
            print('Item produced...')
        # Inform the consumer that production is completed
        self.cv.notify()
        # Release the lock
        self.cv.release()

# Create Consumer class
class Consumer:
    def __init__(self, prod):
        self.prod = prod

    def consume(self):
        # Get lock on condition object
        self.prod.cv.acquire()
        # Wait until notified by Producer
        self.prod.cv.wait(timeout=0)
        # Release the lock
        self.prod.cv.release()
        # Display the contents of list
        print(self.prod.lst)

# Create Producer object
p = Producer()

# Create Consumer object and pass Producer object
c = Consumer(p)

# Create producer and consumer threads
t1 = Thread(target=p.produce)
t2 = Thread(target=c.consume)

# Run the threads
t1.start()
t2.start()
```

**Output:**
```text
C:\>python commu2.py
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
Item produced...
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

---


### Program 15: A Python program that uses a `Queue` in thread communication.

```python
# Thread communication using a queue
from threading import *
from time import *
from queue import *

# Create Producer class
class Producer:
    def __init__(self):
        self.q = Queue()

    def produce(self):
Use code with caution.
# Create 1 to 10 items and add to the queue
for i in range(1, 11):
print('Producing item:', i)
self.q.put(i)
sleep(1)

Create Consumer class

class Consumer:
def init(self, prod):
self.prod = prod
def consume(self):
# Receive 1 to 10 items from the queue
for i in range(1, 11):
print('Receiving item:', self.prod.q.get(i))

Create Producer object

p = Producer()

Create Consumer object and pass Producer object

c = Consumer(p)

Create producer and consumer threads

t1 = Thread(target=p.produce)
t2 = Thread(target=c.consume)

Run the threads

t1.start()
t2.start()
```
Output:
text C:\>python commu3.py Producing item: 1 Receiving item: 1 Producing item: 2 Receiving item: 2 Producing item: 3 Receiving item: 3 Producing item: 4 Receiving item: 4 Producing item: 5 Receiving item: 5 Producing item: 6 Receiving item: 6 Producing item: 7 Receiving item: 7 Producing item: 8 Receiving item: 8 Producing item: 9 Receiving item: 9 Producing item: 10 Receiving item: 10 

Program 16: A Python program to understand the creation of a daemon thread.

```python

Creating a daemon thread

from threading import *
from time import *

To display numbers from 1 to 5 every second

def display():
for i in range(5):
print('Normal thread:', i + 1)
sleep(1)

To display date and time once in every 2 seconds

def display_time():
while True:
print('Daemon thread:', ctime())
sleep(2)

Create a normal thread and attach it to display() and run it

t = Thread(target=display)
t.start()

Create another thread and attach it to display_time()

d = Thread(target=display_time)

Make the thread daemon

d.daemon = True

Run the daemon thread

d.start()
```
Output:
text C:\>python daemon.py Normal thread: 1 Normal thread: 2 Daemon thread: Fri May 20 18:52:06 2016 Daemon thread: Fri May 20 18:52:08 2016 Normal thread: 3 Normal thread: 4 Normal thread: 5
