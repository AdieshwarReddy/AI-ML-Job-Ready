# Python Classes and Objects (Programs 1–14)

---

### Program 1: A Python program to define `Student` class and create an object to it. Also, we will call the method and display the student's details.
```python
# Instance variables and instance method
class Student:
    # This is a special method called constructor
    def __init__(self):
        self.name = 'Vishnu'
        self.age = 20
        self.marks = 900

    # This is an instance method
    def talk(self):
        print('Hi, I am', self.name)
        print('My age is', self.age)
        print('My marks are', self.marks)

# Create an instance to Student class
s1 = Student()

# Call the method using the instance
s1.talk()
```
**Output:**
```text
Hi, I am Vishnu
My age is 20
My marks are 900
```

---

### Program 2: A Python program to create `Student` class with a constructor having more than one parameter.
```python
# Instance vars and instance method v.2.0
class Student:
    # This is constructor
    def __init__(self, n='', m=0):
        self.name = n
        self.marks = m

    # This is an instance method
    def display(self):
        print('Hi', self.name)
        print('Your marks', self.marks)

# Constructor is called without any arguments
s = Student()
s.display()
print('---------------------')

# Constructor is called with 2 arguments
s1 = Student('Lakshmi Roy', 880)
s1.display()
print('---------------------')
```
**Output:**
```text
Hi 
Your marks 0
---------------------
Hi Lakshmi Roy
Your marks 880
---------------------
```

---

### Program 3: A Python program to understand instance variables.
```python
# Instance vars example
class Sample:
    # This is a constructor
    def __init__(self):
        self.x = 10

    # This is an instance method
    def modify(self):
        self.x += 1

# Create 2 instances
s1 = Sample()
s2 = Sample()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)

# Modify x in s1
s1.modify()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)
```
**Output:**
```text
x in s1 = 10
x in s2 = 10
x in s1 = 11
x in s2 = 10
```

---

### Program 4: A Python program to understand class variables or static variables.
```python
# Class vars or static vars example
class Sample:
    # This is a class var
    x = 10

    # This is a class method
    @classmethod
    def modify(cls):
        cls.x += 1

# Create 2 instances
s1 = Sample()
s2 = Sample()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)

# Modify x in s1
s1.modify()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)
```
**Output:**
```text
x in s1 = 10
x in s2 = 10
x in s1 = 11
x in s2 = 11
```

---

### Program 5: A Python program using a `Student` class with instance methods to process the data of several students.
```python
# Instance methods to process data of the objects
class Student:
    # This is a constructor
    def __init__(self, n='', m=0):
        self.name = n
        self.marks = m

    # This is an instance method
    def display(self):
        print('Hi', self.name)
        print('Your marks', self.marks)

    # To calculate grades based on marks
    def calculate(self):
        if self.marks >= 600:
            print('You got first grade')
        elif self.marks >= 500:
            print('You got second grade')
        elif self.marks >= 350:
            print('You got third grade')
        else:
            print('You are failed')

# Create instances with some data from keyboard
n = int(input('How many students? '))

i = 0
while i < n:
    name = input('Enter name: ')
    marks = int(input('Enter marks: '))

    # Create Student class instance and store data
    s = Student(name, marks)
    s.display()
    s.calculate()
    i += 1
    print('---------------------')
```
**Output:**
```text
How many students? 3
Enter name: Vishnu Vardhan
Enter marks: 800
Hi Vishnu Vardhan
Your marks 800
You got first grade
---------------------
Enter name: Tilak Prabhu
Enter marks: 360
Hi Tilak Prabhu
Your marks 360
You got third grade
---------------------
Enter name: Gunasheela
Enter marks: 550
Hi Gunasheela
Your marks 550
You got second grade
---------------------
```

---

### Program 6: A Python program to store data into instances using mutator methods and retrieve data from the instances using accessor methods.
```python
# Accessor and mutator methods
class Student:
    # Mutator method
    def setName(self, name):
        self.name = name

    # Accessor method
    def getName(self):
        return self.name

    # Mutator method
    def setMarks(self, marks):
        self.marks = marks

    # Accessor method
    def getMarks(self):
        return self.marks

# Create instances with some data from keyboard
n = int(input('How many students? '))

i = 0
while i < n:
    # Create Student class instance
    s = Student()
    name = input('Enter name: ')
    s.setName(name)
    marks = int(input('Enter marks: '))
    s.setMarks(marks)

    # Retrieve data from Student class instance
    print('Hi', s.getName())
    print('Your marks', s.getMarks())
    i += 1
    print('---------------------')
```
**Output:**
```text
How many students? 2
Enter name: Vinay Krishna
Enter marks: 890
Hi Vinay Krishna
Your marks 890
---------------------
Enter name: Vimala Rao
Enter marks: 750
Hi Vimala Rao
Your marks 750
---------------------
```

---

### Program 7: A Python program to use class method to handle the common feature of the instances of `Bird` class.
```python
# Understanding class methods
class Bird:
    # This is a class var
    wings = 2

    # This is a class method
    @classmethod
    def fly(cls, name):
        print('{} flies with {} wings'.format(name, cls.wings))

# Display information for 2 birds
Bird.fly('Sparrow')
Bird.fly('Pigeon')
```
**Output:**
```text
Sparrow flies with 2 wings
Pigeon flies with 2 wings
```

---

### Program 8: A Python program to create a static method that counts the number of instances created for a class.
```python
# Understanding static methods
class Myclass:
    # This is class var or static var
    n = 0

    # Constructor that increments n when an instance is created
    def __init__(self):
        Myclass.n = Myclass.n + 1

    # This is a static method to display the no. of instances
    @staticmethod
    def noObjects():
        print('No. of instances created:', Myclass.n)

# Create 3 instances
obj1 = Myclass()
obj2 = Myclass()
obj3 = Myclass()
Myclass.noObjects()
```
**Output:**
```text
No. of instances created: 3
```

---

### Program 9: A Python program to create a static method that calculates the square root value of a given number.
```python
import math

class Sample:
    # A static method to find square root value
    @staticmethod
    def calculate(x):
        result = math.sqrt(x)
        return result

# Accept a number from keyboard
num = float(input('Enter a number: '))

# Call the static method and pass num
res = Sample.calculate(num)
print('The square root of {} is {:.2f}'.format(num, res))
```
**Output:**
```text
Enter a number: 49
The square root of 49.0 is 7.00
```

---

### Program 10: A Python program to create a `Bank` class where deposits and withdrawals can be handled by using instance methods.
```python
# A class to handle deposits and withdrawals in a bank
import sys

class Bank(object):
    """Bank related transactions"""

    # To initialize name and balance instance vars
    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    # To add deposit amount to balance
    def deposit(self, amount):
        self.balance += amount
        return self.balance

    # To deduct withdrawal amount from balance
    def withdraw(self, amount):
        if amount > self.balance:
            print('Balance amount is less, so no withdrawal.')
        else:
            self.balance -= amount
        return self.balance

# Create an account with the given name and balance 0.00 using the Bank class
name = input('Enter name: ')
b = Bank(name)  # This is instance of Bank class

# Repeat continuously till choice is 'e' or 'E'
while True:
    print('d - Deposit, w - Withdraw, e - Exit')
    choice = input('Your choice: ')
    if choice == 'e' or choice == 'E':
        sys.exit()

    # Amount for deposit or withdraw
    amt = float(input('Enter amount: '))

    # Do the transaction
    if choice == 'd' or choice == 'D':
        print('Balance after deposit:', b.deposit(amt))
    elif choice == 'w' or choice == 'W':
        print('Balance after withdrawal:', b.withdraw(amt))
```
**Output:**
```text
Enter name: Madhuri
d - Deposit, w - Withdraw, e - Exit
Your choice: d
Enter amount: 10000
Balance after deposit: 10000.0
d - Deposit, w - Withdraw, e - Exit
Your choice: w
Enter amount: 3500
Balance after withdrawal: 6500.0
d - Deposit, w - Withdraw, e - Exit
Your choice: e
```

---

### Program 11: A Python program to create `Emp` class and make all the members of `Emp` class available to another class, i.e., `Myclass`.
```python
# This class contains employee details
class Emp:
def display(self):
print('Dob = {}/{}/{}'.format(self.dd, self.mm, self.yy))

Creating Person class object

p = Person()
p.display()

Create Dob class object as sub object to Person class object

x = Person().Dob()
x.display()
print(x.yy)
 **Output:** text
Name = Charles
Dob = 10/5/1988
1988
```
