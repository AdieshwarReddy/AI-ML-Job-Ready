Points to Remember

A thread represents a separate path of execution of a group of statements. A thread can be imagined as a light weight process that executes a group of statements

The statements of every Python program are executed by a default thread called 'Main thread

The current_thread().getName() method returns the name of the currently running

thread.

Executing the tasks only one at a time is called single tasking. Single tasking cannot use the processor time in efficient manner.

Executing more than one task at a time is called multitasking. Multitasking utilizes the process time in an optimum manner.

Multitasking is of two types: a) Process-based multitasking and b) thread-based

multitasking.

A running program is an example for a process.

PVM uses an internal global interpreter lock (GIL) that allows only a single thread to execute at any given moment. Thus GIL is thread-safe

SE

We can create a thread by creating an object to Thread class, an -Threaditarget functionname, jargs(arg), arg2.

We can create a thread as an instance of sub class to Thread class. In this case, have to override the run() method of Thread class in the sub class

Race condition is a situation that occurs when threads are not acting in an expected sequence, thus leading to unreliable output. Race condition can be eliminated using thread synchronization'

When a thread is already acting on an object, preventing any other thread from acting on the same object is called thread synchronization or thread safe

The object on which the threads are synchronized is called 'synchronized object or mutex (mutually exclusive lock).

Lock and Semaphore classes are useful to synchronize the threads.

When a thread has locked an object and waiting for another object to be released by another thread, and the other thread is also waiting for the first thread to release the first object, both the threads will continue waiting forever This is called thread deadlock

The notify!) and waiti) methods of Condition class are useful to implement efficient communication between threads.

A queue can also be used to achieve efficient thread communication.

Queues are useful in communication between multiple Producers and multiple Consumers. Moreover, they are thread safe.

A daemon thread is a thread that runs continuously Generally daemon threads are used for background processing.
