# Python Functions, Lambda, Decorators & Generators (Programs 1–46)

---

### Program 1: A function that accepts two values and finds their sum.
```python
# A function to add two numbers
def sum(a, b):
    """This function finds sum of two numbers"""
    c = a + b
    print('Sum:', c)

# Call the function
sum(10, 15)
sum(1.5, 10.75)  # Call second time
```
**Output:**
```text
Sum: 25
Sum: 12.25
```

---

### Program 2: A Python program to find the sum of two numbers and return the result from the function.
```python
# A function to add two numbers
def sum(a, b):
    """This function finds sum of two numbers"""
    c = a + b
    return c  # Return result

# Call the function
x = sum(10, 15)
print('The sum is:', x)

y = sum(1.5, 10.75)
print('The sum is:', y)
```
**Output:**
```text
The sum is: 25
The sum is: 12.25
```

---

### Program 3: A function to test whether a number is even or odd.
```python
# A function to test whether a number is even or odd
def even_odd(num):
    """To know num is even or odd"""
    if num % 2 == 0:
        print(num, "is even")
    else:
        print(num, "is odd")

# Call the function
even_odd(12)
even_odd(13)
```
**Output:**
```text
12 is even
13 is odd
```

---

### Program 4: A Python program to calculate factorial values of numbers.
```python
# A function to calculate factorial value
def fact(n):
    """To find factorial value"""
    prod = 1
    while n >= 1:
        prod *= n
        n -= 1
    return prod

# Display factorials of first 10 numbers
for i in range(1, 11):
    print('Factorial of {} is {}'.format(i, fact(i)))
```
**Output:**
```text
Factorial of 1 is 1
Factorial of 2 is 2
Factorial of 3 is 6
Factorial of 4 is 24
Factorial of 5 is 120
Factorial of 6 is 720
Factorial of 7 is 5040
Factorial of 8 is 40320
Factorial of 9 is 362880
Factorial of 10 is 3628800
```

---

### Program 5: A Python function to check if a given number is prime or not.
```python
# A function to test whether a number is prime or not
def prime(n):
    """To check if n is prime or not"""
    x = 1  # This will be 0 if not prime
    for i in range(2, n):
        if n % i == 0:  # If divisible by any number from 2 to n-1
            x = 0      # Take x as 0
            break
    else:
        x = 1          # Else take x as 1
    return x

# Test if a number is prime or not
num = int(input("Enter a number: "))
result = prime(num)
if result == 1:
    print(num, 'is prime')
else:
    print(num, 'is not prime')
```
**Output:**
```text
Enter a number: 11
11 is prime
```

---

### Program 6: A Python program that generates prime numbers with the help of a function to test prime or not.
```python
# A function to test whether a number is prime or not
def prime(n):
    """To check if n is prime or not"""
    x = 1
    for i in range(2, n):
        if n % i == 0:
            x = 0
            break
    else:
        x = 1
    return x

num = int(input('How many primes do you want? '))

# Generate prime number series
i = 2  # Start with i value 2
c = 1  # This counts the no. of primes
while True:
    if prime(i):
        print(i)
        c += 1
    i += 1
    if c > num:
        break
```
**Output:**
```text
How many primes do you want? 10
2
3
5
7
11
13
17
19
23
29
```

---

### Program 7: A Python program to understand how a function returns two values.
```python
# A function that returns two results
def sum_sub(a, b):
    """This function returns results of addition and subtraction of a, b"""
    c = a + b
    d = a - b
    return c, d

# Get the results from the sum_sub() function
x, y = sum_sub(10, 5)

# Display the results
print("Result of addition:", x)
print("Result of subtraction:", y)
```
**Output:**
```text
Result of addition: 15
Result of subtraction: 5
```

---

### Program 8: A function that returns the results of addition, subtraction, multiplication, and division.
```python
# A function that returns multiple results
def sum_sub_mul_div(a, b):
    """This function returns results of addition, subtraction, multiplication and division of a, b"""
    c = a + b
    d = a - b
    e = a * b
    f = a / b
    return c, d, e, f

# Get results from sum_sub_mul_div() function and store into t
t = sum_sub_mul_div(10, 5)

# Display the results using for loop
print('The results are:')
for i in t:
    print(i, end=', ')
```
**Output:**
```text
The results are:
15, 5, 50, 2.0, 
```

---

### Program 9: A Python program to see how to assign a function to a variable.
```python
# Assign a function to a variable
def display(str):
    return 'Hai ' + str

# Assign function to variable x
x = display("Krishna")
print(x)
```
**Output:**
```text
Hai Krishna
```

---

### Program 10: A Python program to know how to define a function inside another function.
```python
# Define a function inside another function
def display(str):
    def message():
        return 'How are U? '
    result = message() + str
    return result

# Call display() function
print(display("Krishna"))
```
**Output:**
```text
How are U? Krishna
```

---

### Program 11: A Python program to know how to pass a function as parameter to another function.
```python
# Functions can be passed as parameters to other functions
def display(fun):
    return 'Hai ' + fun

def message():
    return 'How are U?'

# Call display() function and pass message() function
print(display(message()))
```
**Output:**
```text
Hai How are U?
```

---

### Program 12: A Python program to know how a function can return another function.
```python
# Functions can return other functions
def display():
    def message():
        return 'How are U?'
    return message

# Call display() function and it returns message() function
fun = display()

# In the following code, fun refers to the name: message
print(fun())
```
**Output:**
```text
How are U?
```

---

### Program 13: A Python program to pass an integer to a function and modify it.
```python
# Passing an integer to a function
def modify(x):
    """Reassign a value to the variable"""
    x = 15
    print(x, id(x))

# Call modify() and pass x
x = 10
modify(x)
print(x, id(x))
```
**Output:**
```text
15 1617805096
10 1617805016
```

---

### Program 14: A Python program to pass a list to a function and modify it.
```python
# Passing a list to a function
def modify(lst):
    """To add a new element to list"""
    lst.append(9)
    print(lst, id(lst))

# Call modify and pass lst
lst = [1, 2, 3, 4]
modify(lst)
print(lst, id(lst))
```
**Output:**
```text
[1, 2, 3, 4, 9] 37762552
[1, 2, 3, 4, 9] 37762552
```

---

### Program 15: A Python program to show creating a new object inside the function doesn't modify outside object.
```python
# Passing a list to a function
def modify(lst):
    """To create a new list"""
    lst = [10, 11, 12]
    print(lst, id(lst))

# Call modify() and pass lst
lst = [1, 2, 3, 4]
modify(lst)
print(lst, id(lst))
```
**Output:**
```text
[10, 11, 12] 29505976
[1, 2, 3, 4] 29505016
```

---

### Program 16: A Python program to understand the positional arguments of a function.
```python
# Positional arguments demo
def attach(s1, s2):
    """To join s1 and s2 and display total string"""
    s3 = s1 + s2
    print('Total string: ' + s3)

# Call attach() and pass 2 strings
attach('New', 'York')  # Positional arguments
```
**Output:**
```text
Total string: NewYork
```

---

### Program 17: A Python program to understand the keyword arguments of a function.
```python
# Keyword arguments demo
def grocery(item, price):
    """To display the given arguments"""
    print('Item = %s' % item)
    print('Price = %.2f' % price)

# Call grocery() and pass 2 arguments
grocery(item='Sugar', price=50.75)    # Keyword arguments
grocery(price=88.00, item='Oil')      # Keyword arguments
```
**Output:**
```text
Item = Sugar
Price = 50.75
Item = Oil
Price = 88.00
```

---

### Program 18: A Python program to understand the use of default arguments in a function.
```python
# Default arguments demo
def grocery(item, price=40.00):
    """To display the given arguments"""
    print('Item = %s' % item)
    print('Price = %.2f' % price)

# Call grocery() and pass arguments
grocery(item='Sugar', price=50.75)  # Pass 2 arguments
grocery(item='Sugar')               # Default value for price is used
```
**Output:**
```text
Item = Sugar
Price = 50.75


print(next(g))  # Display 'B'
print(next(g))  # Display 'C'
print(next(g))  # Error
 **Output:** text
A
B
C
Traceback (most recent call last):
File "fun.py", line 14, in 
print(next(g))  # Error
StopIteration
```

Program 43: A Python program to calculate the gross salary and net salary of an employee (Save as employee.py for Program 44).

```python

To calculate dearness allowance

def da(basic):
"""da is 80% of basic salary"""
da = basic * 80 / 100
return da

To calculate house rent allowance

def hra(basic):
"""hra is 15% of basic salary"""
hra = basic * 15 / 100
return hra

To calculate provident fund amount

def pf(basic):
"""pf is 12% of basic salary"""
pf = basic * 12 / 100
return pf

To calculate income tax payable by employee

def itax(gross):
"""tax is calculated at 10% on gross"""
tax = gross * 0.1
return tax

This is the main program


Calculate gross salary of employee by taking basic

basic = float(input('Enter basic salary: '))

Calculate gross salary

gross = basic + da(basic) + hra(basic)
print('Your gross salary: {:10.2f}'.format(gross))

Calculate net salary

net = gross - pf(basic) - itax(gross)
print('Your net salary: {:10.2f}'.format(net))
 **Output:** text
Enter basic salary: 20000
Your gross salary:   39000.00
Your net salary:     32700.00
```

Program 44: A Python program that uses the functions of employee module and calculates the gross and net salaries of an employee.

```python

Using employee module to calculate gross and net salaries of an employee

from employee import *

Calculate gross salary of employee by taking basic

basic = float(input('Enter basic salary: '))

Calculate gross salary

gross = basic + da(basic) + hra(basic)
print('Your gross salary: {:10.2f}'.format(gross))

Calculate net salary

net = gross - pf(basic) - itax(gross)
print('Your net salary: {:10.2f}'.format(net))
 **Output:** text
Enter basic salary: 15000
Your gross salary:   29250.00
Your net salary:     24525.00
```

Program 45: A Python program using the special __name__ variable (Save as one.py).

```python

Python program to display a message. Save this as one.py

def display():
print('Hello Python!')
if name == 'main':
display()  # Call display function
print('This code is run as a program')
else:
print('This code is run as a module')
 **Output:** text
Hello Python!
This code is run as a program
```

Program 46: A Python program that imports the previous Python program as a module (Save as two.py).

```python

In this program one.py is imported as a module. Save this as two.py

import one
one.display()  # Call module one's display() function
 **Output:** text
This code is run as a module
Hello Python!
```
