# Python Inheritance & Polymorphism (Programs 1–24)

---

### Program 1: A Python program to create `Teacher` class and store it into `teacher.py` module.
```python
# This is Teacher class. Save this code in teacher.py file
class Teacher:
    def setid(self, id):
        self.id = id

    def getid(self):
        return self.id

    def setname(self, name):
        self.name = name

    def getname(self):
        return self.name

    def setaddress(self, address):
        self.address = address

    def getaddress(self):
        return self.address

    def setsalary(self, salary):
        self.salary = salary

    def getsalary(self):
        return self.salary
```
*(Note: This is a module file `teacher.py` and produces no direct output until imported.)*

---

### Program 2: A Python program to use the `Teacher` class.
```python
# Save this code as inh.py file
# Using Teacher class
from teacher import Teacher

# Create instance
t = Teacher()

# Store data into the instance
t.setid(10)
t.setname('Prakash')
t.setaddress('HNO-10, Rajouri gardens, Delhi')
t.setsalary(25000.50)

# Retrieve data from instance and display
print('id =', t.getid())
print('name =', t.getname())
print('address =', t.getaddress())
print('salary =', t.getsalary())
```
**Output:**
```text
id = 10
name = Prakash
address = HNO-10, Rajouri gardens, Delhi
salary = 25000.5
```

---

### Program 3: A Python program to create `Student` class and store it into `student.py` module.
```python
# This is Student class v1.0. Save it as student.py
class Student:
    def setid(self, id):
        self.id = id

    def getid(self):
        return self.id

    def setname(self, name):
        self.name = name

    def getname(self):
        return self.name

    def setaddress(self, address):
        self.address = address

    def getaddress(self):
        return self.address

    def setmarks(self, marks):
        self.marks = marks

    def getmarks(self):
        return self.marks
```
*(Note: This is a module file `student.py` and produces no direct output until imported.)*

---

### Program 4: A Python program to use the `Student` class which is already available in `student.py`.
```python
# Save this code as inh.py
# Using Student class
from student import Student

# Create instance
s = Student()

# Store data into the instance
s.setid(100)
s.setname('Rakesh')
s.setaddress('HNO-22, Ameerpet, Hyderabad')
s.setmarks(970)

# Retrieve data from instance and display
print('id =', s.getid())
print('name =', s.getname())
print('address =', s.getaddress())
print('marks =', s.getmarks())
```
**Output:**
```text
id = 100
name = Rakesh
address = HNO-22, Ameerpet, Hyderabad
marks = 970
```

---

### Program 5: A Python program to create `Student` class by deriving it from the `Teacher` class.
```python
# Student class v2.0. Save it as student.py
from teacher import Teacher

class Student(Teacher):
    def setmarks(self, marks):
        self.marks = marks

    def getmarks(self):
        return self.marks
```
*(Note: When used with Program 4, it produces the exact same output by inheriting `id`, `name`, and `address` methods from `Teacher`.)*

---

### Program 6: A Python program to access the base class constructor from sub class.
```python
# Base class constructor is available to sub class
class Father:
    def __init__(self):
        self.property = 800000.00

    def display_property(self):
        print('Father\'s property =', self.property)

class Son(Father):
    pass  # We do not want to write anything in the sub class

# Create sub class instance and display father's property
s = Son()
s.display_property()
```
**Output:**
```text
Father's property = 800000.0
```

---

### Program 7: A Python program to override super class constructor and method in sub class.
```python
# Overriding the base class constructor and method in sub class
class Father:
    def __init__(self):
        self.property = 800000.00

    def display_property(self):
        print('Father\'s property =', self.property)

class Son(Father):
    def __init__(self):
        self.property = 200000.00

    def display_property(self):
        print('Child\'s property =', self.property)

# Create sub class instance and display child's property
s = Son()
s.display_property()
```
**Output:**
```text
Child's property = 200000.0
```

---

### Program 8: A Python program to call the super class constructor in the sub class using `super()`.
```python
# Accessing base class constructor in sub class
class Father:
    def __init__(self, property=0):
        self.property = property

    def display_property(self):
        print('Father\'s property =', self.property)

class Son(Father):
    def __init__(self, property1=0, property=0):
        super().__init__(property)
        self.property1 = property1

    def display_property(self):
        print('Total property of child =', self.property1 + self.property)

# Create sub class instance and display total property
s = Son(200000.00, 800000.00)
s.display_property()
```
**Output:**
```text
Total property of child = 1000000.0
```

---

### Program 9: A Python program to access base class constructor and method in the sub class using `super()`.
```python
# Accessing base class constructor and method in the sub class
class Square:
    def __init__(self, x):
        self.x = x

    def area(self):
        print('Area of square =', self.x * self.x)

class Rectangle(Square):
    def __init__(self, x, y):
        super().__init__(x)
        self.y = y

    def area(self):
        super().area()
        print('Area of rectangle =', self.x * self.y)

# Find areas of square and rectangle
a, b = [float(x) for x in input("Enter two measurements: ").split()]
r = Rectangle(a, b)
r.area()
```
**Output:**
```text
Enter two measurements: 10 5.5
Area of square = 100.0
Area of rectangle = 55.0
```

---

### Program 10: A Python program showing single inheritance in which two sub classes are derived from a single base class.
```python
# Single inheritance
class Bank(object):
    cash = 100000000

    @classmethod
    def available_cash(cls):
        print(cls.cash)

class AndhraBank(Bank):
    pass

class StateBank(Bank):
    cash = 20000000

    @classmethod
    def available_cash(cls):
        print(cls.cash + Bank.cash)

a = AndhraBank()
a.available_cash()

s = StateBank()
s.available_cash()
```
**Output:**
```text
100000000
120000000
```

---

### Program 11: A Python program to implement multiple inheritance using two base classes.
```python
# Multiple inheritance
class Father:
    def height(self):
        print('Height is 6.0 foot')

class Mother:
    def color(self):
        print('Color is brown')

class Child(Father, Mother):
    pass

c = Child()
print('Child\'s inherited qualities:')
c.height()
c.color()
```
**Output:**
```text
Child's inherited qualities:
Height is 6.0 foot
Color is brown
```

---

### Program 12: A Python program to prove that only one class constructor is available to sub class in multiple inheritance.
```python
# When super classes have constructors
class A(object):
    def __init__(self):
        self.a = 'a'
        print(self.a)

class B(object):
    def __init__(self):
        self.b = 'b'
        print(self.b)

class C(A, B):
    def __init__(self):
        self.c = 'c'
        print(self.c)
        super().__init__()

# Access the super class instance vars from C
o = C()  # o is object of class C
```
**Output:**
```text
c
a
```

---

### Program 13: A Python program to access all the instance variables of both the base classes in multiple inheritance.
```python
# When super classes have constructors - v2.0
class A(object):
    def __init__(self):
        self.a = 'a'
        print(self.a)
        super().__init__()

class B(object):
    def __init__(self):
        self.b = 'b'
        print(self.b)
        super().__init__()

class C(A, B):
    def __init__(self):
        self.c = 'c'
        print(self.c)
        super().__init__()

# Access the super class instance vars from C
o = C()  # o is object of class C
```
**Output:**
```text
c
a
b
```

---

### Program 14: A Python program to understand the order of execution of methods in several base classes according to MRO.
```python
# Multiple inheritance with several classes (Method Resolution Order)
class A(object):
    def method(self):
        print('A class method')
        super().method()

class B(object):
    def method(self):
        print('B class method')
        super().method()

class C(object):
    def method(self):
        print('C class method')

class X(A, B):
    def method(self):
        print('X class method')
        super().method()

class Y(B, C):
    def method(self):
        print('Y class method')
        super().method()

class P(X, Y, C):
    def method(self):
        print('P class method')
        super().method()

p = P()
p.method()
```


**Output:** text
Sum of three = 45
Sum of two = 36.05
Please enter two or three arguments
```

Program 24: A Python program to override the super class method in sub class.

```python

Method overriding

import math
class Square:
def area(self, x):
print('Square area = %.4f' % (x * x))
class Circle(Square):
def area(self, x):
print('Circle area = %.4f' % (math.pi * x * x))

Call area() using sub class object

c = Circle()
c.area(15)
 **Output:** text
Circle area = 706.8583
```
