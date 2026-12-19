# Chapter 16: Exceptions in Python (Programs 1–16)

---

### Program 1: A Python program to understand the compile-time error.

```python
# Example for compile-time error
x = 1
if x == 1
    print('Where is colon?')
```

**Output:**
```text
C:\>python ex.py
  File "ex.py", line 3
    if x == 1
             ^
SyntaxError: invalid syntax
```

---

### Program 2: A Python program to demonstrate compile-time error.

```python
# Another compile-time error
x = 10
if x % 2 == 0:
    print(x, 'is divisible by 2')
        print(x, 'is even number')
```

**Output:**
```text
C:\>python ex.py
  File "ex.py", line 5
    print(x, 'is even number')
    ^
IndentationError: unexpected indent
```

---

### Program 3: A Python program to understand runtime errors.

```python
# Example for runtime error
def concat(a, b):
    print(a + b)

# Call concat() and pass arguments
concat('Hai', 25)
```

**Output:**
```text
C:\>python ex.py
Traceback (most recent call last):
  File "ex.py", line 6, in <module>
    concat('Hai', 25)
  File "ex.py", line 3, in concat
    print(a + b)
TypeError: can only concatenate str (not "int") to str
```

---

### Program 4: A Python program to demonstrate runtime error.

```python
# Another runtime error
animal = ['Dog', 'Cat', 'Horse', 'Donkey']
print(animal[4])
```

**Output:**
```text
C:\>python ex.py
Traceback (most recent call last):
  File "ex.py", line 3, in <module>
    print(animal[4])
IndexError: list index out of range
```

---

### Program 5: A Python program to increment the salary of an employee by 15% (Logical Error).

```python
# Logical error
def increment(sal):
    sal = sal * 15 / 100
    return sal

# Call increment() and pass salary
sal = increment(5000.00)
print('Incremented salary = %.2f' % sal)
```

**Output:**
```text
C:\>python ex.py
Incremented salary = 750.00
```

---

### Program 6: A Python program to understand the effect of an exception.

```python
# An exception example
# Open a file
f = open("myfile", "w")

# Do some processing on the file
# Accept a, b values, store the result of a/b into the file
a, b = [int(x) for x in input("Enter two numbers: ").split()]
c = a / b
f.write("Writing %d into myfile" % c)

# Close the file
f.close()
print('File closed')
```

**Output:**
```text
C:\>python ex.py
Enter two numbers: 10 2
File closed

C:\>python ex.py
Enter two numbers: 10 0
Traceback (most recent call last):
  File "ex.py", line 8, in <module>
    c = a / b
ZeroDivisionError: division by zero
```

---

### Program 7: A Python program to handle the `ZeroDivisionError` exception.

```python
# An exception handling example
try:
    f = open("myfile", "w")
    a, b = [int(x) for x in input("Enter two numbers: ").split()]
    c = a / b
    f.write("Writing %d into myfile" % c)
except ZeroDivisionError:
    print('Division by zero happened')
    print('Please do not enter 0 in input')
finally:
    f.close()
    print('File closed')
```

**Output:**
```text
C:\>python ex.py
Enter two numbers: 10 2
File closed

C:\>python ex.py
Enter two numbers: 10 0
Division by zero happened
Please do not enter 0 in input
File closed
```

---

### Program 8: A Python program to handle syntax error given by `eval()` function.

```python
# Example for syntax error
try:
    date = eval(input("Enter date: "))
except SyntaxError:
    print('Invalid date entered')
else:
    print('You entered:', date)
```

**Output:**
```text
C:\>python ex.py
Enter date: 2016, 10, 3
You entered: (2016, 10, 3)

C:\>python ex.py
Enter date: 2016, 10a, 3
Invalid date entered
```

---

### Program 9: A Python program to handle `IOError` produced by `open()` function.

```python
# Example for IOError
# Accept a filename
try:
    name = input('Enter filename: ')
    f = open(name, 'r')
except IOError:
    print('File not found:', name)
else:
    n = len(f.readlines())
    print(name, 'has', n, 'lines')
    f.close()
```

**Output:**
```text
C:\>python ex.py
Enter filename: ex.py
ex.py has 11 lines

C:\>python ex.py
Enter filename: abcd
File not found: abcd
```

---

### Program 10: A Python program to handle multiple exceptions.

```python
# Example for two exceptions
# A function to find total and average of list elements
def avg(list):
    tot = 0
    for x in list:
        tot += x
    avg = tot / len(list)
    return tot, avg

# Call the avg() and pass a list
try:
    t, a = avg([1, 2, 3, 4, 5, 'a'])  # Here, give empty list and try.
    print('Total = {}, Average = {}'.format(t, a))
except TypeError:
    print('Type Error, please provide numbers.')
except ZeroDivisionError:
    print('ZeroDivisionError, please do not give empty list.')
```

**Output:**
```text
C:\>python ex.py
Type Error, please provide numbers.
```

---

### Program 11: A Python program to understand the usage of `try` with `finally` blocks.

```python
# try without except block
try:
    x = int(input('Enter a number: '))
    y = 1 / x
finally:
    print("We are not catching the exception.")
print("The inverse is:", y)
```

**Output:**
```text
C:\>python ex.py
Enter a number: 5
We are not catching the exception.
The inverse is: 0.2
```

---

### Program 12: A Python program using the `assert` statement and catching `AssertionError`.

```python
# Handling AssertionError
try:
    x = int(input('Enter a number between 5 and 10: '))
    assert x >= 5 and x <= 10
    print('The number entered:', x)
except AssertionError:
    print("The condition is not fulfilled")
```

**Output:**
```text
C:\>python ex.py
Enter a number between 5 and 10: 12
The condition is not fulfilled
```

> **Note:** The same program can be rewritten using a message after the condition in the `assert` statement. When the condition is `False`, the message is passed to `AssertionError` object `obj` that can be displayed in the `except` block as shown in Program 13.

---

### Program 13: A Python program to use the `assert` statement with a message.

```python
# Handling AssertionError v 2.0
try:
    x = int(input('Enter a number between 5 and 10: '))
    assert x >= 5 and x <= 10, "Your input is not correct"
    print('The number entered:', x)
except AssertionError as obj:
    print(obj)
```

**Output:**
```text
C:\>python ex.py
Enter a number between 5 and 10: 12
Your input is not correct
```

---

### Program 14: A Python program to create our own exception and raise it when needed.

```python
# Create our own exception
class MyException(Exception):
    def __init__(self, arg):
        self.msg = arg

# Write code where exception may raise
# To raise the exception, use raise statement
def check(dict):
    for k, v in dict.items():
        print('Name = {:15s} Balance = {:10.2f}'.format(k, v))
        if v < 2000.00:
            raise MyException('Balance amount is less in the account of ' + k)

# Our own exception is handled using try and except blocks
bank = {'Raj': 5000.00, 'Vani': 8900.50, 'Ajay': 1990.00, 'Naresh': 3000.00}
try:
    check(bank)
except MyException as me:
    print(me)
```

**Output:**
```text
C:\>python ex.py
Name = Raj             Balance =    5000.00
Name = Vani            Balance =    8900.50
Name = Ajay            Balance =    1990.00
Balance amount is less in the account of Ajay
```

---

### Program 15: A Python program that creates a log file with errors and critical messages.

```python
# Understanding logging of error messages
import logging

# Store messages into mylog.txt file
# Store only the messages with level equal to or more than that of ERROR
logging.basicConfig(filename='mylog.txt', level=logging.ERROR)

# These messages are stored into the file
logging.error("There is an error in the program.")
logging.critical("There is a problem in the design.")

# But these are not stored
logging.warning("The project is going slow.")
logging.info("You are a junior programmer.")
logging.debug("Line no. 10 contains syntax error.")
```

**Output (`mylog.txt`):**
```text
ERROR:root:There is an error in the program.
CRITICAL:root:There is a problem in the design.
```

---

### Program 16: A Python program to store the messages released by any exception into a log file.

```python
# Logging all messages from a program
import logging

# Store logging messages into log.txt file
logging.basicConfig(filename='log.txt', level=logging.ERROR)

try:
    a = int(input('Enter a number: '))
    b = int(input('Enter another number: '))
    c = a / b
except Exception as e:
    logging.exception(e)
else:
    print('The result of division:', c)
```

**Output:**
```text
Use code with caution.
C:>python ex.py
Enter a number: 10
Enter another number: 20
The result of division: 0.5
C:>python ex.py
Enter a number: 10
Enter another number: 0
C:>python ex.py
Enter a number: 10
Enter another number: ab
```
