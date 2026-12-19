# PROGRAM 1
# A Python program to understand that a class method
# is shared by all of its objects.

class Myclass:
    def calculate(self, x):
        print('Square value=', x*x)

obj1 = Myclass()
obj1.calculate(2)

obj2 = Myclass()
obj2.calculate(3)

obj3 = Myclass()
obj3.calculate(4)

# Output:
# Square value= 4
# Square value= 9
# Square value= 16


# PROGRAM 2
# A Python program to create an abstract class and
# subclasses which implement its abstract method.

from abc import ABC, abstractmethod
import math

class Myclass(ABC):
    @abstractmethod
    def calculate(self, x):
        pass

class Sub1(Myclass):
    def calculate(self, x):
        print('Square value=', x*x)

class Sub2(Myclass):
    def calculate(self, x):
        print('Square root=', math.sqrt(x))

class Sub3(Myclass):
    def calculate(self, x):
        print('Cube value=', x**3)

obj1 = Sub1()
obj1.calculate(16)

obj2 = Sub2()
obj2.calculate(16)

obj3 = Sub3()
obj3.calculate(16)

# Output:
# Square value= 256
# Square root= 4.0
# Cube value= 4096


# PROGRAM 3
# A Python program to create a Car abstract class
# containing a variable, a concrete method and
# two abstract methods.

from abc import ABC, abstractmethod

class Car(ABC):
    def __init__(self, regno):
        self.regno = regno

    def openTank(self):
        print('Fill the fuel into the tank')
        print('for the car with regno', self.regno)

    @abstractmethod
    def steering(self):
        pass

    @abstractmethod
    def braking(self):
        pass

# Output:
# No output


# PROGRAM 4
# A Python program in which Maruti subclass
# implements the abstract methods of Car.

class Maruti(Car):
    def steering(self):
        print('Maruti uses manual steering')
        print('Drive the car')

    def braking(self):
        print('Maruti uses hydraulic brakes')
        print('Apply brakes and stop it')

m = Maruti(1001)
m.openTank()
m.steering()
m.braking()

# Output:
# Fill the fuel into the tank
# for the car with regno 1001
# Maruti uses manual steering
# Drive the car
# Maruti uses hydraulic brakes
# Apply brakes and stop it


# PROGRAM 5
# A Python program in which Santro subclass
# implements the abstract methods of Car.

class Santro(Car):
    def steering(self):
        print('Santro uses power steering')
        print('Drive the car')

    def braking(self):
        print('Santro uses gas brakes')
        print('Apply brakes and stop it')

s = Santro(7878)
s.openTank()
s.steering()
s.braking()

# Output:
# Fill the fuel into the tank
# for the car with regno 7878
# Santro uses power steering
# Drive the car
# Santro uses gas brakes
# Apply brakes and stop it


# PROGRAM 6
# A Python program to develop an interface
# that connects to any database.

from abc import ABC, abstractmethod

class Myclass(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

class Oracle(Myclass):
    def connect(self):
        print('Connecting to Oracle database...')

    def disconnect(self):
        print('Disconnected from Oracle.')

class Sybase(Myclass):
    def connect(self):
        print('Connecting to Sybase database...')

    def disconnect(self):
        print('Disconnected from Sybase.')

class Database:
    name = input('Enter database name: ')
    classname = globals()[name]
    x = classname()
    x.connect()
    x.disconnect()

# Output:
# Enter database name: Oracle
# Connecting to Oracle database...
# Disconnected from Oracle.


# PROGRAM 7
# A Python program which contains an interface
# Printer and subclasses to send text to any printer.

from abc import ABC, abstractmethod

class Printer(ABC):
    @abstractmethod
    def printit(self, text):
        pass

    @abstractmethod
    def disconnect(self):
        pass

class IBM(Printer):
    def printit(self, text):
        print(text)

    def disconnect(self):
        print('Printing completed on IBM printer.')

class Epson(Printer):
    def printit(self, text):
        print(text)

    def disconnect(self):
        print('Printing completed on Epson printer.')

class UsePrinter:
    with open('config.txt', 'r') as f:
        name = f.readline().strip()

    classname = globals()[name]
    x = classname()
    x.printit('Hello, this is sent to printer')
    x.disconnect()

# Output:
# Hello, this is sent to printer
# Printing completed on Epson printer.
