

Python Programming Lab & Practical Reference (Chapters 3–24)

====================================================================================
**Chapter 3 — Datatypes in Python**

Hide Code
Download diagram SVG
ASCII
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — NUMBER SYSTEMS & BYTE ARRAYS (CHAPTER 3)          |
+-----------------------------------------------------------------------+

|  Base 2  (Binary)      : 0b1010   -> int('1010', 2)   = 10           |
|  Base 8  (Octal)       : 0o12     -> int('12', 8)     = 10           |
|  Base 16 (Hexadecimal) : 0xA      -> int('A', 16)     = 10           |
|  Base 10 (Decimal)     : 10       -> standard integer                |
|                                                                       |
|  bytes     : [ immutable ]  e.g. b'ABC'      -> cannot edit in place  |
|  bytearray : [ mutable   ]  bytearray([...]) -> can edit in place     |
+-----------------------------------------------------------------------+
Use code with caution.

3.1 Addition of Two Complex Numbers

• Problem: Write a Python program to display the addition of two complex numbers.
• Code:python
c1 = 3 + 4j
c2 = 1 - 2j
total = c1 + c2
print("First complex number:", c1)
print("Second complex number:", c2)
print("Sum:", total)
Use code with caution.
• Output:text
First complex number: (3+4j)
Second complex number: (1-2j)
Sum: (4+2j)
Use code with caution.

3.2 Convert Different Number Systems to Decimal

• Problem: Write a Python program to convert numbers from different number systems into the decimal number system.
• Code:python
binary_val = "1010"
octal_val = "12"
hex_val = "A"

print("Binary to decimal:", int(binary_val, 2))
print("Octal to decimal:", int(octal_val, 8))
print("Hexadecimal to decimal:", int(hex_val, 16))
Use code with caution.
• Output:text
Binary to decimal: 10
Octal to decimal: 10
Hexadecimal to decimal: 10
Use code with caution.

3.3 Convert Number Systems to Decimal Using a Function

• Problem: Write a Python program using a function to convert numbers from different number systems into the decimal number system.
• Code:python
def to_decimal(num_str, base):
    return int(num_str, base)

print("1101 (base 2) ->", to_decimal("1101", 2))
print("17 (base 8) ->", to_decimal("17", 8))
print("1F (base 16) ->", to_decimal("1F", 16))
Use code with caution.
• Output:text
1101 (base 2) -> 13
17 (base 8) -> 15
1F (base 16) -> 31
Use code with caution.

3.4 Create a bytes Array and Display Elements

• Problem: Write a Python program to create a bytes type array and display its elements.
• Code:python
data = bytes([65, 66, 67, 68])
print("Bytes object:", data)
for b in data:
    print(b, end=" ")
print()
Use code with caution.
• Output:text
Bytes object: b'ABCD'
65 66 67 68
Use code with caution.

3.5 Create a bytearray Array and Retrieve Elements

• Problem: Write a Python program to create a bytearray type array and retrieve its elements.
• Code:python
arr = bytearray([10, 20, 30, 40])
arr[0] = 15
print("Bytearray:", arr)
print("First element:", arr[0])
for item in arr:
    print(item)
Use code with caution.
• Output:text
Bytearray: bytearray(b'\x0f\x14\x1e(')
First element: 15
15
20
30
40
Use code with caution.

=============================================================================================================
**Chapter 5 — Input and Output**

Hide Code
Download diagram SVG
ASCII
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON INPUT, TYPECASTING & CLI ARGS (CHAPTER 5)  |
+-----------------------------------------------------------------------+

|  Keyboard Input:  input("Prompt: ")  --->  Always returns <class 'str'>|
|                        |                                              |
|         +--------------+--------------+--------------+                |
|         v              v              v              v                |
|      int(x)        float(x)       eval(x)       x.split(',')          |
|   (Integer)       (Decimal)     (Expression)   (List of strings)      |
|                                                                       |
|  Command-Line:  python app.py 10 20                                   |
|                 sys.argv -> ['app.py', '10', '20']                    |
|                 argparse -> Structured flags, types & --help menu     |
+-----------------------------------------------------------------------+
Use code with caution.

5.1 Accept a String from the Keyboard and Display It

• Problem: Write a Python program to accept a string from the keyboard and display it.
• Code:python
text = input("Enter a string: ")
print("You entered:", text)
Use code with caution.
• Output:text
Enter a string: Hello Python
You entered: Hello Python
Use code with caution.

5.2 Accept a Character as a String

• Problem: Write a Python program to accept a character as a string.
• Code:python
ch = input("Enter a character: ")
print("Character entered:", ch)
print("Data type:", type(ch))
Use code with caution.
• Output:text
Enter a character: A
Character entered: A
Data type: <class 'str'>
Use code with caution.

5.3 Accept a Single Character from the Keyboard

• Problem: Write a Python program to accept a single character from the keyboard.
• Code:python
ch = input("Enter a single character: ")[0]
print("Single character:", ch)
Use code with caution.
• Output:text
Enter a single character: Python
Single character: P
Use code with caution.

5.4 Accept an Integer Number from the Keyboard

• Problem: Write a Python program to accept an integer number from the keyboard.
• Code:python
s = input("Enter an integer: ")
num = int(s)
print("Integer entered:", num)
Use code with caution.
• Output:text
Enter an integer: 42
Integer entered: 42
Use code with caution.

5.5 Accept an Integer Number Using Another Method

• Problem: Write a Python program to accept an integer number from the keyboard using another method.
• Code:python
num = int(input("Enter an integer: "))
print("Integer entered:", num)
Use code with caution.
• Output:text
Enter an integer: 99
Integer entered: 99
Use code with caution.

5.6 Accept a Floating-Point Number from the Keyboard

• Problem: Write a Python program to accept a floating-point number from the keyboard.
• Code:python
num = float(input("Enter a floating-point number: "))
print("Float entered:", num)
Use code with caution.
• Output:text
Enter a floating-point number: 3.14
Float entered: 3.14
Use code with caution.

5.7 Accept Two Integer Numbers from the Keyboard

• Problem: Write a Python program to accept two integer numbers from the keyboard.
• Code:python
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
print("First number:", a, "Second number:", b)
Use code with caution.
• Output:text
Enter first integer: 10
Enter second integer: 20
First number: 10 Second number: 20
Use code with caution.

5.8 Accept Two Numbers and Find Their Sum

• Problem: Write a Python program to accept two numbers and find their sum.
• Code:python
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Sum:", a + b)
Use code with caution.
• Output:text
Enter first number: 12.5
Enter second number: 7.5
Sum: 20.0
Use code with caution.

5.9 Find the Sum and Product of Two Numbers

• Problem: Write a Python program to find the sum and product of two numbers.
• Code:python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", a + b)
print("Product:", a * b)
Use code with caution.
• Output:text
Enter first number: 5
Enter second number: 6
Sum: 11
Product: 30
Use code with caution.

5.10 Convert Numbers from Other Number Systems into Decimal

• Problem: Write a Python program to convert numbers from other number systems into the decimal number system.
• Code:python
b_str = input("Enter binary number: ")
o_str = input("Enter octal number: ")
h_str = input("Enter hexadecimal number: ")

print("Decimal from Binary:", int(b_str, 2))
print("Decimal from Octal:", int(o_str, 8))
print("Decimal from Hex:", int(h_str, 16))
Use code with caution.
• Output:text
Enter binary number: 1011
Enter octal number: 15
Enter hexadecimal number: 1A
Decimal from Binary: 11
Decimal from Octal: 13
Decimal from Hex: 26
Use code with caution.

5.11 Accept Three Integers in the Same Line and Display Their Sum

• Problem: Write a Python program to accept three integers in the same line and display their sum.
• Code:python
a, b, c = [int(x) for x in input("Enter three integers separated by space: ").split()]
print("Sum:", a + b + c)
Use code with caution.
• Output:text
Enter three integers separated by space: 10 20 30
Sum: 60
Use code with caution.

5.12 Accept Three Integers Separated by Commas and Display Their Sum

• Problem: Write a Python program to accept three integers separated by commas and display their sum.
• Code:python
a, b, c = [int(x) for x in input("Enter three integers separated by commas: ").split(',')]
print("Sum:", a + b + c)
Use code with caution.
• Output:text
Enter three integers separated by commas: 5, 15, 25
Sum: 45
Use code with caution.

5.13 Accept a Group of Strings Separated by Commas and Display Them

• Problem: Write a Python program to accept a group of strings separated by commas and display them.
• Code:python
items = [s.strip() for s in input("Enter strings separated by commas: ").split(',')]
for item in items:
    print(item)
Use code with caution.
• Output:text
Enter strings separated by commas: Apple, Banana, Cherry
Apple
Banana
Cherry
Use code with caution.

5.14 Evaluate an Expression Entered from the Keyboard

• Problem: Write a Python program to evaluate an expression entered from the keyboard.
• Code:python
expr = input("Enter an arithmetic expression: ")
result = eval(expr)
print("Result:", result)
Use code with caution.
• Output:text
Enter an arithmetic expression: 10 + 5 * 2
Result: 20
Use code with caution.

5.15 Accept a List and Display It

• Problem: Write a Python program to accept a list and display it.
• Code:python
lst = eval(input("Enter a list: "))
print("List:", lst)
Use code with caution.
• Output:text
Enter a list: [10, 20, 30, 40]
List: [10, 20, 30, 40]
Use code with caution.

5.16 Accept a Tuple and Display It

• Problem: Write a Python program to accept a tuple and display it.
• Code:python
tpl = eval(input("Enter a tuple: "))
print("Tuple:", tpl)
Use code with caution.
• Output:text
Enter a tuple: (1, 2, 3, 4)
Tuple: (1, 2, 3, 4)
Use code with caution.

5.17 Display Command-Line Arguments

• Problem: Write a Python program to display command-line arguments.
• Code:python
import sys

print("Number of arguments:", len(sys.argv))
print("Arguments list:", sys.argv)
for arg in sys.argv:
    print(arg)
Use code with caution.
• Output:text
# Run via terminal: python demo.py hello 123
Number of arguments: 3
Arguments list: ['demo.py', 'hello', '123']
demo.py
hello
123
Use code with caution.

5.18 Find the Sum of Two Numbers Using Command-Line Arguments

• Problem: Write a Python program to find the sum of two numbers using command-line arguments.
• Code:python
import sys

num1 = int(sys.argv[1])
num2 = int(sys.argv[2])
print("Sum:", num1 + num2)
Use code with caution.
• Output:text
# Run via terminal: python add.py 15 25
Sum: 40
Use code with caution.

5.19 Find the Sum of Even Numbers Using Command-Line Arguments

• Problem: Write a Python program to find the sum of even numbers using command-line arguments.
• Code:python
import sys

total = 0
for arg in sys.argv[1:]:
    val = int(arg)
    if val % 2 == 0:
        total += val
print("Sum of even numbers:", total)
Use code with caution.
• Output:text
# Run via terminal: python evensum.py 2 3 4 5 6
Sum of even numbers: 12
Use code with caution.

5.20 Use argparse to Find the Square of a Given Number

• Problem: Write a Python program using argparse to find the square of a given number.
• Code:python
import argparse

parser = argparse.ArgumentParser(description="Find square of a number")
parser.add_argument("num", type=int, help="An integer number")
args = parser.parse_args()

print("Square:", args.num ** 2)
Use code with caution.
• Output:text
# Run via terminal: python sq.py 7
Square: 49
Use code with caution.

5.21 Add Two Numbers Using argparse

• Problem: Write a Python program to add two numbers using argparse.
• Code:python
import argparse

parser = argparse.ArgumentParser(description="Add two numbers")
parser.add_argument("n1", type=float, help="First number")
parser.add_argument("n2", type=float, help="Second number")
args = parser.parse_args()

print("Sum:", args.n1 + args.n2)
Use code with caution.
• Output:text
# Run via terminal: python add_args.py 12.5 7.5
Sum: 20.0
Use code with caution.

5.22 Find the Power of a Number When Raised to a Particular Power

• Problem: Write a Python program to find the power of a number when raised to a particular power.
• Code:python
import argparse

parser = argparse.ArgumentParser(description="Calculate base raised to power")
parser.add_argument("base", type=int, help="Base number")
parser.add_argument("exp", type=int, help="Exponent")
args = parser.parse_args()

print("Result:", args.base ** args.exp)
Use code with caution.
• Output:text
# Run via terminal: python power.py 2 5
Result: 32
Use code with caution.

5.23 Accept One or More Arguments and Display Them as List Elements

• Problem: Write a Python program to accept one or more arguments and display them as list elements.
• Code:python
import argparse

parser = argparse.ArgumentParser(description="Display arguments as a list")
parser.add_argument("items", nargs="+", help="One or more values")
args = parser.parse_args()

print("List elements:", args.items)
Use code with caution.
• Output:text
# Run via terminal: python list_args.py red green blue
List elements: ['red', 'green', 'blue']
Use code with caution.

================================================================================================================
**Chapter 6 — Control Statements **
ASCII
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — CONTROL FLOW & LOOP EXECUTION (CHAPTER 6)         |
+-----------------------------------------------------------------------+

|  IF / ELIF / ELSE:                                                    |
|  [Condition 1] --True--> [Block 1] ---> (Exit)                        |
|       | False                                                         |
|  [Condition 2] --True--> [Block 2] ---> (Exit)                        |
|       | False                                                         |
|  [Else Block] ------------------------> (Exit)                        |
|                                                                       |
|  LOOP JUMP STATEMENTS:                                                |
|  break    ---> Immediately exits the entire loop                      |
|  continue ---> Skips remaining body & jumps to next iteration         |
|  pass     ---> Null operation (placeholder; does nothing)             |
|  assert   ---> Raises AssertionError if condition is False            |
+-----------------------------------------------------------------------+
Use code with caution.

Chapter 6 — Control Statements


Conditional Statements


6.1 Calculate the Area of a Circle

• Problem: Write a Python program to calculate the area of a circle.
• Code:
python
import math

r = float(input("Enter radius of the circle: "))
area = math.pi * r * r
print(f"Area of circle: {area:.2f}")
Use code with caution.
• Output:
text
Enter radius of the circle: 5
Area of circle: 78.54
Use code with caution.

6.2 Express a Digit in Words

• Problem: Write a Python program to express a digit in words.
• Code:
python
digit = 5
if digit == 0: print("Zero")
elif digit == 1: print("One")
elif digit == 2: print("Two")
elif digit == 3: print("Three")
elif digit == 4: print("Four")
elif digit == 5: print("Five")
elif digit == 6: print("Six")
elif digit == 7: print("Seven")
elif digit == 8: print("Eight")
elif digit == 9: print("Nine")
else: print("Not a single digit")
Use code with caution.
• Output:
text
Five
Use code with caution.

6.3 Display a Group of Messages When a Condition is True

• Problem: Write a Python program to display a group of messages when a condition is true.
• Code:
python
s = "Python"
if s == "Python":
    print("Welcome to Python programming.")
    print("It is easy to learn.")
    print("Have fun coding!")
Use code with caution.
• Output:
text
Welcome to Python programming.
It is easy to learn.
Have fun coding!
Use code with caution.

6.4 Test Whether a Number is Even or Odd

• Problem: Write a Python program to test whether a number is even or odd.
• Code:
python
num = 10
if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")
Use code with caution.
• Output:
text
10 is Even
Use code with caution.

6.5 Accept a Number from the Keyboard and Test Even or Odd

• Problem: Write a Python program to accept a number from the keyboard and test whether it is even or odd.
• Code:
python
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")
Use code with caution.
• Output:
text
Enter a number: 7
7 is Odd
Use code with caution.

6.6 Test Whether a Given Number is Between 1 and 10

• Problem: Write a Python program to test whether a given number is between 1 and 10.
• Code:
python
num = int(input("Enter a number: "))
if 1 <= num <= 10:
    print("You entered", num, "which is between 1 and 10.")
else:
    print("You entered", num, "which is NOT between 1 and 10.")
Use code with caution.
• Output:
text
Enter a number: 6
You entered 6 which is between 1 and 10.
Use code with caution.

6.7 Determine Whether a Given Number is Zero, Positive, or Negative

• Problem: Write a Python program to determine whether a given number is zero, positive, or negative.
• Code:
python
num = float(input("Enter a number: "))
if num == 0:
    print("The number is Zero")
elif num > 0:
    print(num, "is Positive")
else:
    print(num, "is Negative")
Use code with caution.
• Output:
text
Enter a number: -4
-4.0 is Negative
Use code with caution.

6.8 Accept a Numeric Digit from the Keyboard and Display It in Words

• Problem: Write a Python program to accept a numeric digit from the keyboard and display it in words.
• Code:
python
words = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
d = int(input("Enter a digit (0-9): "))
if 0 <= d <= 9:
    print(words[d])
else:
    print("Invalid digit")
Use code with caution.
• Output:
text
Enter a digit (0-9): 8
Eight
Use code with caution.

Loops


6.9 Display Numbers from 1 to 10 Using a while Loop

• Problem: Write a Python program to display numbers from 1 to 10 using a while loop.
• Code:
python
x = 1
while x <= 10:
    print(x, end=" ")
    x += 1
print()
Use code with caution.
• Output:
text
1 2 3 4 5 6 7 8 9 10
Use code with caution.

6.10 Display Even Numbers Between 100 and 200

• Problem: Write a Python program to display even numbers between 100 and 200.
• Code:
python
x = 100
while x <= 200:
    print(x, end=" ")
    x += 2
print()
Use code with caution.
• Output:
text
100 102 104 106 ... 198 200
Use code with caution.

6.11 Display Even Numbers Between m and n

• Problem: Write a Python program to display even numbers between m and n.
• Code:
python
m = int(input("Enter start value m: "))
n = int(input("Enter end value n: "))
if m % 2 != 0:
    m += 1
while m <= n:
    print(m, end=" ")
    m += 2
print()
Use code with caution.
• Output:
text
Enter start value m: 5
Enter end value n: 14
6 8 10 12 14
Use code with caution.

6.12 Display Characters of a String Using a for Loop

• Problem: Write a Python program to display characters of a string using a for loop.
• Code:
python
s = "Hello"
for ch in s:
    print(ch)
Use code with caution.
• Output:
text
H
e
l
l
o
Use code with caution.

6.13 Display Each Character of a String Using Sequence Indexing

• Problem: Write a Python program to display each character of a string using sequence indexing.
• Code:
python
s = "Python"
for i in range(len(s)):
    print(f"Index {i}: {s[i]}")
Use code with caution.
• Output:
text
Index 0: P
Index 1: y
Index 2: t
Index 3: h
Index 4: o
Index 5: n
Use code with caution.

6.14 Display Odd Numbers from 1 to 10 Using range()

• Problem: Write a Python program to display odd numbers from 1 to 10 using the range() function.
• Code:
python
for i in range(1, 11, 2):
    print(i, end=" ")
print()
Use code with caution.
• Output:
text
1 3 5 7 9
Use code with caution.

6.15 Display Numbers from 10 to 1 in Descending Order

• Problem: Write a Python program to display numbers from 10 to 1 in descending order.
• Code:
python
for i in range(10, 0, -1):
    print(i, end=" ")
print()
Use code with caution.
• Output:
text
10 9 8 7 6 5 4 3 2 1
Use code with caution.

6.16 Display the Elements of a List Using a for Loop

• Problem: Write a Python program to display the elements of a list using a for loop.
• Code:
python
lst = [10, 20.5, "Python", True]
for item in lst:
    print(item)
Use code with caution.
• Output:
text
10
20.5
Python
True
Use code with caution.

6.17 Display and Find the Sum of a List of Numbers Using a for Loop

• Problem: Write a Python program to display and find the sum of a list of numbers using a for loop.
• Code:
python
nums = [10, 20, 30, 40, 50]
total = 0
for n in nums:
    print(n)
    total += n
print("Sum =", total)
Use code with caution.
• Output:
text
10
20
30
40
50
Sum = 150
Use code with caution.

6.18 Display and Find the Sum of a List of Numbers Using a while Loop

• Problem: Write a Python program to display and find the sum of a list of numbers using a while loop.
• Code:
python
nums = [10, 20, 30, 40, 50]
total = 0
i = 0
while i < len(nums):
    print(nums[i])
    total += nums[i]
    i += 1
print("Sum =", total)
Use code with caution.
• Output:
text
10
20
30
40
50
Sum = 150
Use code with caution.

6.19 Display Stars in a Right-Angled Triangular Form Using Nested Loops

• Problem: Write a Python program to display stars in a right-angled triangular form using nested loops.
• Code:
python
for i in range(1, 6):
    for j in range(1, i + 1):
        print("* ", end="")
    print()
Use code with caution.
• Output:
text
* 
* * 
* * * 
* * * * 
* * * * * 
Use code with caution.

6.20 Display Stars in a Right-Angled Triangular Form Using a Single Loop

• Problem: Write a Python program to display stars in a right-angled triangular form using a single loop.
• Code:
python
for i in range(1, 6):
    print("* " * i)
Use code with caution.
• Output:
text
* 
* * 
* * * 
* * * * 
* * * * * 
Use code with caution.

6.21 Display Stars in an Equilateral Triangular Form Using a Single for Loop

• Problem: Write a Python program to display stars in an equilateral triangular form using a single for loop.
• Code:
python
n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)
Use code with caution.
• Output:
text
    * 
   * * 
  * * * 
 * * * * 
* * * * * 
Use code with caution.

6.22 Display Numbers from 1 to 100 in Proper Format

• Problem: Write a Python program to display numbers from 1 to 100 in proper format.
• Code:
python
for x in range(1, 11):
    for y in range(1, 11):
        print(f"{x * y:4d}", end="")
    print()
Use code with caution.
• Output:
text
   1   2   3   4   5   6   7   8   9  10
   2   4   6   8  10  12  14  16  18  20
   ...
  10  20  30  40  50  60  70  80  90 100
Use code with caution.

6.23 Search for an Element in a List

• Problem: Write a Python program to search for an element in a list.
• Code:
python
group = [10, 20, 30, 40, 50]
search = int(input("Enter element to search: "))
for element in group:
    if search == element:
        print("Element found in group")
        break
else:
    print("Element not found in group")
Use code with caution.
• Output:
text
Enter element to search: 30
Element found in group
Use code with caution.

break, continue, pass, assert


6.24 Display Numbers from 10 to 6 and Break When Number is 5

• Problem: Write a Python program to display numbers from 10 to 6 and break the loop when the number is 5.
• Code:
python
x = 10
while x >= 1:
    print(x)
    x -= 1
    if x == 5:
        break
print("Out of loop")
Use code with caution.
• Output:
text
10
9
8
7
6
Out of loop
Use code with caution.

6.25 Display Numbers from 1 to 5 Using continue

• Problem: Write a Python program to display numbers from 1 to 5 using the continue statement.
• Code:
python
x = 0
while x < 10:
    x += 1
    if x > 5:
        continue
    print(x)
print("Out of loop")
Use code with caution.
• Output:
text
1
2
3
4
5
Out of loop
Use code with caution.

6.26 Demonstrate That pass Does Nothing

• Problem: Write a Python program to demonstrate that the pass statement does nothing.
• Code:
python
x = 0
while x < 5:
    x += 1
    if x == 3:
        pass
    print(x)
Use code with caution.
• Output:
text
1
2
3
4
5
Use code with caution.

6.27 Retrieve Only Negative Numbers from a List

• Problem: Write a Python program to retrieve only negative numbers from a list.
• Code:
python
nums = [1, 2, 3, -4, -5, -6, 7]
for i in nums:
    if i >= 0:
        pass
    else:
        print(i)
Use code with caution.
• Output:
text
-4
-5
-6
Use code with caution.

6.28 Use assert to Ensure User Enters a Number Greater Than Zero

• Problem: Write a Python program using assert to ensure that the user enters a number greater than zero.
• Code:
python
x = int(input("Enter a number greater than 0: "))
assert x > 0, "Wrong input entered"
print("You entered:", x)
Use code with caution.
• Output:
text
Enter a number greater than 0: 5
You entered: 5
Use code with caution.

6.29 Handle AssertionError Generated by assert

• Problem: Write a Python program to handle the AssertionError generated by an assert statement.
• Code:
python
x = int(input("Enter a number greater than 0: "))
try:
    assert x > 0
    print("You entered:", x)
except AssertionError:
    print("Wrong input entered")
Use code with caution.
• Output:
text
Enter a number greater than 0: -2
Wrong input entered
Use code with caution.

Functions and Series


6.30 Write a Function to Find the Sum of Two Numbers

• Problem: Write a function to find the sum of two numbers.
• Code:
python
def add(a, b):
    print("Sum =", a + b)

add(10, 15)
Use code with caution.
• Output:
text
Sum = 25
Use code with caution.

6.31 Function That Returns the Sum of Two Numbers

• Problem: Write a Python program containing a function that returns the sum of two numbers.
• Code:
python
def add(a, b):
    return a + b

res = add(10, 25)
print("Result =", res)
Use code with caution.
• Output:
text
Result = 35
Use code with caution.

6.32 Display a Series of Prime Numbers

• Problem: Write a Python program to display a series of prime numbers.
• Code:
python
max_num = int(input("Display primes up to: "))
for num in range(2, max_num + 1):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end=" ")
print()
Use code with caution.
• Output:
text
Display primes up to: 20
2 3 5 7 11 13 17 19
Use code with caution.

6.33 Generate the Fibonacci Number Series

• Problem: Write a Python program to generate the Fibonacci number series.
• Code:
python
n = int(input("How many Fibonacci numbers? "))
f1, f2 = 0, 1
count = 0
while count < n:
    print(f1, end=" ")
    f1, f2 = f2, f1 + f2
    count += 1
print()
Use code with caution.
• Output:
text
How many Fibonacci numbers? 7
0 1 1 2 3 5 8
Use code with caution.

6.34 Calculate Sine Value of an Angle in Degrees Using the Sine Series

• Problem: Write a Python program to calculate the sine value of an angle in degrees using the sine series.
• Code:
python
import math

deg = float(input("Enter angle in degrees: "))
x = math.radians(deg)
sine_val = 0
sign = 1
for i in range(1, 20, 2):
    sine_val += sign * (x ** i) / math.factorial(i)
    sign *= -1
print(f"sin({deg}) = {sine_val:.4f}")
Use code with caution.
• Output:
text
Enter angle in degrees: 30
sin(30.0) = 0.5000
Use code with caution.

6.35 Calculate Cosine Value of an Angle in Degrees Using the Cosine Series

• Problem: Write a Python program to calculate the cosine value of an angle in degrees using the cosine series.
• Code:
python
import math

deg = float(input("Enter angle in degrees: "))
x = math.radians(deg)
cos_val = 1.0
sign = -1
for i in range(2, 20, 2):
    cos_val += sign * (x ** i) / math.factorial(i)
    sign *= -1
print(f"cos({deg}) = {cos_val:.4f}")
Use code with caution.
• Output:
text
Enter angle in degrees: 60
cos(60.0) = 0.5000
Use code with caution.

6.36 Evaluate the Exponential Series

• Problem: Write a Python program to evaluate the exponential series.
• Code:
python
import math

x = float(input("Enter value of x: "))
exp_val = 0
for i in range(20):
    exp_val += (x ** i) / math.factorial(i)
print(f"e^{x} = {exp_val:.4f}")
Use code with caution.
• Output:
text
Enter value of x: 1
e^1.0 = 2.7183
==================================================================================================================
**Chapter 7 — Arrays in Python**

+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON ARRAYS & NUMPY MEMORY MODEL (CHAPTER 7)    |
+-----------------------------------------------------------------------+

|  1. Standard array.array('i', [10, 20, 30])                           |
|     - Homogeneous elements only (typecode: 'i' int, 'f' float, 'u' str)|
|     - Contiguous memory block: [ 10 | 20 | 30 ]                       |
|                                  0    1    2                          |
|                                                                       |
|  2. NumPy Aliasing vs. View vs. Deep Copy                             |
|     b = a          --> Alias : Same object & same data buffer         |
|     b = a.view()   --> View  : New array object, shares data buffer   |
|     b = a.copy()   --> Copy  : Independent object & separate buffer   |
+-----------------------------------------------------------------------+


Chapter 7 — Arrays in Python


Python Array Module


7.1 Create an Integer-Type Array

• Problem: Write a Python program to create an integer-type array.
• Code:
python
import array

a = array.array('i', [5, 6, -7, 8])
print("The array elements are:")
for element in a:
    print(element)
Use code with caution.
• Output:
text
The array elements are:
5
6
-7
8
Use code with caution.


7.2 Create Another Integer-Type Array

• Problem: Write a Python program to create another integer-type array.
• Code:
python
from array import *

a = array('i', [10, 20, 30, 40, 50])
print("The array elements are:")
for element in a:
    print(element, end=" ")
print()
Use code with caution.
• Output:
text
The array elements are:
10 20 30 40 50
Use code with caution.

7.3 Create an Array Containing a Group of Characters

• Problem: Write a Python program to create an array containing a group of characters.
• Code:
python
from array import *

arr = array('u', ['a', 'b', 'c', 'd', 'e'])
print("The character array elements are:")
for ch in arr:
    print(ch, end=" ")
print()
Use code with caution.
• Output:
text
The character array elements are:
a b c d e
Use code with caution.

7.4 Create One Array from Another Array

• Problem: Write a Python program to create one array from another array.
• Code:
python
from array import *

arr1 = array('d', [1.5, 2.5, -3.5, 4.0])
arr2 = array(arr1.typecode, (a * 3 for a in arr1))

print("Elements of arr2:")
for i in arr2:
    print(i)
Use code with caution.
• Output:
text
Elements of arr2:
4.5
7.5
-10.5
12.0
Use code with caution.

7.5 Retrieve Elements of an Array Using Array Indexing

• Problem: Write a Python program to retrieve elements of an array using array indexing.
• Code:
python
from array import *

x = array('i', [10, 20, 30, 40, 50])
n = len(x)
for i in range(n):
    print(x[i], end=" ")
print()
Use code with caution.
• Output:
text
10 20 30 40 50
Use code with caution.

7.6 Retrieve Elements of an Array Using a while Loop

• Problem: Write a Python program to retrieve elements of an array using a while loop.
• Code:
python
from array import *

x = array('i', [10, 20, 30, 40, 50])
n = len(x)
i = 0
while i < n:
    print(x[i], end=" ")
    i += 1
print()
Use code with caution.
• Output:
text
10 20 30 40 50
Use code with caution.

7.7 Demonstrate the Effects of Slicing Operations on an Array

• Problem: Write a Python program to demonstrate the effects of slicing operations on an array.
• Code:
python
from array import *

x = array('i', [10, 20, 30, 40, 50, 60, 70])
print("x[1:4]  =", x[1:4])
print("x[0:]   =", x[0:])
print("x[:4]   =", x[:4])
print("x[-4:]  =", x[-4:])
print("x[-4:-1]=", x[-4:-1])
print("x[0:7:2]=", x[0:7:2])
Use code with caution.
• Output:
text
x[1:4]  = array('i', [20, 30, 40])
x[0:]   = array('i', [10, 20, 30, 40, 50, 60, 70])
x[:4]   = array('i', [10, 20, 30, 40])
x[-4:]  = array('i', [40, 50, 60, 70])
x[-4:-1]= array('i', [40, 50, 60])
x[0:7:2]= array('i', [10, 30, 50, 70])
Use code with caution.

7.8 Retrieve and Display a Range of Elements Using Slicing

• Problem: Write a Python program to retrieve and display a range of elements from an array using slicing.
• Code:
python
from array import *

x = array('i', [10, 20, 30, 40, 50, 60, 70])
for i in x[2:5]:
    print(i)
Use code with caution.
• Output:
text
30
40
50
Use code with caution.

7.9 Demonstrate Various Methods of the array Class

• Problem: Write a Python program to demonstrate various methods of the array class.
• Code:
python
from array import *

arr = array('i', [10, 20, 30, 40, 50])
print("Original array:", arr)

arr.append(30)
arr.append(60)
print("After append(30) and append(60):", arr)

arr.insert(1, 99)
print("After insert(1, 99):", arr)

arr.remove(20)
print("After remove(20):", arr)

n = arr.pop()
print("Popped element:", n)
print("After pop():", arr)

print("Index of 30:", arr.index(30))

lst = arr.tolist()
print("Converted to list:", lst)
Use code with caution.
• Output:
text
Original array: array('i', [10, 20, 30, 40, 50])
After append(30) and append(60): array('i', [10, 20, 30, 40, 50, 30, 60])
After insert(1, 99): array('i', [10, 99, 20, 30, 40, 50, 30, 60])
After remove(20): array('i', [10, 99, 30, 40, 50, 30, 60])
Popped element: 60
After pop(): array('i', [10, 99, 30, 40, 50, 30])
Index of 30: 2
Converted to list: [10, 99, 30, 40, 50, 30]
Use code with caution.

7.10 Store Student Marks in an Array and Find Total and Percentage

• Problem: Write a Python program to store student marks in an array and find the total and percentage.
• Code:
python
from array import *

marks = array('i', [int(x) for x in input("Enter marks separated by space: ").split()])
total = sum(marks)
n = len(marks)
percent = total / n

print("Total marks:", total)
print(f"Percentage: {percent:.2f}%")
Use code with caution.
• Output:
text
Enter marks separated by space: 80 75 90 85 70
Total marks: 400
Percentage: 80.00%
Use code with caution.

7.11 Sort Array Elements Using Bubble Sort

• Problem: Write a Python program to sort array elements using the bubble sort technique.
• Code:
python
from array import *

x = array('i', [40, 10, 50, 20, 30])
n = len(x)

for i in range(n - 1):
    for j in range(n - 1 - i):
        if x[j] > x[j + 1]:
            x[j], x[j + 1] = x[j + 1], x[j]

print("Sorted array:", x.tolist())
Use code with caution.
• Output:
text
Sorted array: [10, 20, 30, 40, 50]
Use code with caution.

7.12 Search for the Position of an Element Using Sequential Search

• Problem: Write a Python program to search for the position of an element using sequential search.
• Code:
python
from array import *

x = array('i', [10, 25, 30, 45, 50])
s = int(input("Enter element to search: "))
found = False

for i in range(len(x)):
    if s == x[i]:
        print("Found at position:", i + 1)
        found = True
        break

if not found:
    print("Not found in the array")
Use code with caution.
• Output:
text
Enter element to search: 30
Found at position: 3
Use code with caution.

7.13 Search for the Position of an Element Using index()

• Problem: Write a Python program to search for the position of an element using the index() method.
• Code:
python
from array import *

x = array('i', [10, 25, 30, 45, 50])
s = int(input("Enter element to search: "))

try:
    pos = x.index(s)
    print("Found at position:", pos + 1)
except ValueError:
    print("Not found in the array")
Use code with caution.
• Output:
text
Enter element to search: 45
Found at position: 4
Use code with caution.

NumPy Arrays


7.14 Create a Simple Array Using NumPy

• Problem: Write a Python program to create a simple array using NumPy.
• Code:
python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print(arr)
Use code with caution.
• Output:
text
[10 20 30 40 50]
Use code with caution.

7.15 Another Version of NumPy Array Creation

• Problem: Write another version of the NumPy array creation program.
• Code:
python
from numpy import *

arr = array([10, 20, 30, 40, 50], int)
print(arr)
Use code with caution.
• Output:
text
[10 20 30 40 50]
Use code with caution.

7.16 Third Version of NumPy Array Creation (Float Type)

• Problem: Write another version of the NumPy array creation program.
• Code:
python
import numpy as np

arr = np.array([1.5, 2.5, 3.5, 4.5], dtype=float)
print(arr)
Use code with caution.
• Output:
text
[1.5 2.5 3.5 4.5]
Use code with caution.

7.17 Create a Character-Type Array Containing a Group of Characters

• Problem: Write a Python program to create a character-type array containing a group of characters.
• Code:
python
import numpy as np

arr = np.array(['a', 'b', 'c', 'd', 'e'])
print(arr)
Use code with caution.
• Output:
text
['a' 'b' 'c' 'd' 'e']
Use code with caution.

7.18 Create a String-Type Array Using NumPy

• Problem: Write a Python program to create a string-type array using NumPy.
• Code:
python
import numpy as np

arr = np.array(['Delhi', 'Hyderabad', 'Mumbai', 'Chennai'], dtype=str)
print(arr)
Use code with caution.
• Output:
text
['Delhi' 'Hyderabad' 'Mumbai' 'Chennai']
Use code with caution.

7.19 Create an Array from Another Array

• Problem: Write a Python program to create an array from another array.
• Code:
python
import numpy as np

a = np.array([1, 2, 3, 4, 5])
b = np.array(a)
c = a
print("a =", a)
print("b =", b)
print("c =", c)
Use code with caution.
• Output:
text
a = [1 2 3 4 5]
b = [1 2 3 4 5]
c = [1 2 3 4 5]
Use code with caution.

7.20 Create an Array with Five Equally Spaced Points Using linspace()

• Problem: Write a Python program to create an array with five equally spaced points using linspace().
• Code:
python
import numpy as np

a = np.linspace(0, 10, 5)
print("a =", a)
Use code with caution.
• Output:
text
a = [ 0.   2.5  5.   7.5 10. ]
Use code with caution.

7.21 Create an Array Using logspace()

• Problem: Write a Python program to create an array using logspace().
• Code:
python
import numpy as np

a = np.logspace(1, 4, 5)
for i in a:
    print(f"{i:.1f}", end=" ")
print()
Use code with caution.
• Output:
text
10.0 56.2 316.2 1778.3 10000.0
Use code with caution.

7.22 Create an Array Containing Even Numbers Up to 10

• Problem: Write a Python program to create an array containing even numbers up to 10.
• Code:
python
import numpy as np

a = np.arange(2, 11, 2)
print(a)
Use code with caution.
• Output:
text
[ 2  4  6  8 10]
Use code with caution.

7.23 Create Arrays Using zeros() and ones()

• Problem: Write a Python program to create arrays using zeros() and ones().
• Code:
python
import numpy as np

a = np.zeros(5, int)
b = np.ones(5)
print("Zeros:", a)
print("Ones:", b)
Use code with caution.
• Output:
text
Zeros: [0 0 0 0 0]
Ones: [1. 1. 1. 1. 1.]
Use code with caution.

7.24 Perform Mathematical Operations on a NumPy Array

• Problem: Write a Python program to perform mathematical operations on a NumPy array.
• Code:
python
import numpy as np

arr = np.array([10, 20, 30, 40])
print("Original array:", arr)
print("After adding 5:", arr + 5)
print("After subtracting 5:", arr - 5)
print("After multiplying by 5:", arr * 5)
print("After dividing by 5:", arr / 5)
print("Sin values:", np.sin(arr))
print("Log values:", np.log(arr))
print("Mean value:", np.mean(arr))
print("Sum value:", np.sum(arr))
Use code with caution.
• Output:
text
Original array: [10 20 30 40]
After adding 5: [15 25 35 45]
After subtracting 5: [ 5 15 25 35]
After multiplying by 5: [ 50 100 150 200]
After dividing by 5: [2. 4. 6. 8.]
Sin values: [-0.54402111  0.91294525 -0.98803162  0.74511316]
Log values: [2.30258509 2.99573227 3.40119738 3.68887945]
Mean value: 25.0
Sum value: 100
Use code with caution.

7.25 Compare Two Arrays and Display the Resulting Boolean Array

• Problem: Write a Python program to compare two arrays and display the resulting Boolean array.
• Code:
python
import numpy as np

a = np.array([1, 2, 3, 0])
b = np.array([0, 2, 3, 1])

print("a == b:", a == b)
print("a > b :", a > b)
print("a <= b:", a <= b)
Use code with caution.
• Output:
text
a == b: [False  True  True False]
a > b : [ True False False False]
a <= b: [False  True  True  True]
Use code with caution.

7.26 Demonstrate the Effects of any() and all() Functions

• Problem: Write a Python program to demonstrate the effects of the any() and all() functions.
• Code:
python
import numpy as np

a = np.array([1, 2, 3, 0])
b = np.array([0, 2, 3, 1])
c = a > b

print("Result of any():", np.any(c))
print("Result of all():", np.all(c))

if np.any(a > b):
    print("a contains at least one element greater than b")
Use code with caution.
• Output:
text
Result of any(): True
Result of all(): False
a contains at least one element greater than b
Use code with caution.

7.27 Demonstrate the Use of logical_and(), logical_or(), and logical_not()

• Problem: Write a Python program to understand the use of logical functions (logical_and(), logical_or(), logical_not()).
• Code:
python
import numpy as np

a = np.array([1, 2, 3], int)
b = np.array([0, 2, 3], int)

print("logical_and:", np.logical_and(a > 0, a < 4))
print("logical_or :", np.logical_or(b >= 0, b == 1))
print("logical_not:", np.logical_not(b))
Use code with caution.
• Output:
text
logical_and: [ True  True  True]
logical_or : [ True  True  True]
logical_not: [ True False False]
Use code with caution.

7.28 Compare Corresponding Elements of Two Arrays and Retrieve Biggest Elements (where())

• Problem: Write a Python program to compare corresponding elements of two arrays and retrieve the biggest elements.
• Code:
python
import numpy as np

a = np.array([10, 21, 30, 40, 51], int)
b = np.array([1, 22, 3, 44, 5], int)

c = np.where(a > b, a, b)
print("Biggest elements:", c)
Use code with caution.
• Output:
text
Biggest elements: [10 22 30 44 51]
Use code with caution.

7.29 Retrieve Non-Zero Elements from an Array

• Problem: Write a Python program to retrieve non-zero elements from an array.
• Code:
python
import numpy as np

a = np.array([1, 2, 0, -1, 0, 6], int)
c = np.nonzero(a)

print("Non-zero indices:", c[0])
print("Non-zero elements:", a[c])
Use code with caution.
• Output:
text
Non-zero indices: [0 1 3 5]
Non-zero elements: [ 1  2 -1  6]
Use code with caution.

7.30 Alias an Array and Understand the Effect of Aliasing

• Problem: Write a Python program to alias an array and understand the effect of aliasing.
• Code:
python
import numpy as np

a = np.arange(1, 6)
b = a
print("Original array a:", a)
print("Alias array b   :", b)

b[0] = 99
print("After modification:")
print("Original array a:", a)
print("Alias array b   :", b)
Use code with caution.
• Output:
text
Original array a: [1 2 3 4 5]
Alias array b   : [1 2 3 4 5]
After modification:
Original array a: [99  2  3  4  5]
Alias array b   : [99  2  3  4  5]
Use code with caution.

7.31 Create a View of an Existing Array

• Problem: Write a Python program to create a view of an existing array.
• Code:
python
import numpy as np

a = np.arange(1, 6)
b = a.view()
print("Original array a:", a)
print("View array b    :", b)

b[0] = 99
print("After modification:")
print("Original array a:", a)
print("View array b    :", b)
Use code with caution.
• Output:
text
Original array a: [1 2 3 4 5]
View array b    : [1 2 3 4 5]
After modification:
Original array a: [99  2  3  4  5]
View array b    : [99  2  3  4  5]
Use code with caution.

7.32 Copy an Array into Another Array

• Problem: Write a Python program to copy an array into another array.
• Code:
python
import numpy as np

a = np.arange(1, 6)
b = a.copy()
print("Original array a:", a)
print("Copy array b    :", b)

b[0] = 99
print("After modification:")
print("Original array a:", a)
print("Copy array b    :", b)
Use code with caution.
• Output:
text
Original array a: [1 2 3 4 5]
Copy array b    : [1 2 3 4 5]
After modification:
Original array a: [1 2 3 4 5]
Copy array b    : [99  2  3  4  5]
Use code with caution.

7.33 Understand Slicing Operations on NumPy Arrays

• Problem: Write a Python program to understand slicing operations on NumPy arrays.
• Code:
python
import numpy as np

a = np.arange(10, 17)
print("a =", a)
print("a[1:6:2] =", a[1:6:2])
print("a[::]    =", a[::])
print("a[::-2]  =", a[::-2])
print("a[:-2:]  =", a[:-2:])
Use code with caution.
• Output:
text
a = [10 11 12 13 14 15 16]
a[1:6:2] = [11 13 15]
a[::]    = [10 11 12 13 14 15 16]
a[::-2]  = [16 14 12 10]
a[:-2:]  = [10 11 12 13 14]
Use code with caution.

7.34 Retrieve and Display NumPy Array Elements Using Indexing

• Problem: Write a Python program to retrieve and display NumPy array elements using indexing.
• Code:
python
import numpy as np

a = np.arange(10, 16)
print("a =", a)
b = a[1:6:2]
for i in b:
    print(i)
Use code with caution.
• Output:
text
a = [10 11 12 13 14 15]
11
13
15
Use code with caution.

7.35 Retrieve Elements from a 2D Array Using for Loops

• Problem: Write a Python program to retrieve elements from a 2D array using for loops.
• Code:
python
import numpy as np

a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
arr = np.array(a)

for i in range(len(arr)):
    for j in range(len(arr[i])):
        print(arr[i][j], end=" ")
    print()
Use code with caution.
• Output:
text
1 2 3 
4 5 6 
7 8 9 
Use code with caution.

7.36 Retrieve Elements from a 3D Array

• Problem: Write a Python program to retrieve elements from a 3D array.
• Code:
python
import numpy as np

a = [[[1, 2, 3], [4, 5, 6]],
     [[7, 8, 9], [10, 11, 12]]]
arr = np.array(a)

for i in range(len(arr)):
    for j in range(len(arr[i])):
        for k in range(len(arr[i][j])):
            print(arr[i][j][k], end="\t")
        print()
    print()
Use code with caution.
• Output:
text
1	2	3	
4	5	6	

7	8	9	
10	11	12	
Use code with caution.

7.37 Accept a Matrix from the Keyboard and Display Its Transpose

• Problem: Write a Python program to accept a matrix from the keyboard and display its transpose.
• Code:
python
import numpy as np

r, c = [int(a) for a in input("Enter rows, cols: ").split()]
str_vals = input("Enter matrix elements: ")
x = np.reshape(np.matrix(str_vals), (r, c))

print("Original Matrix:")
print(x)
print("Transpose Matrix:")
print(x.transpose())
Use code with caution.
• Output:
text
Enter rows, cols: 2 3
Enter matrix elements: 1 2 3 4 5 6
Original Matrix:
[[1 2 3]
 [4 5 6]]
Transpose Matrix:
[[1 4]
 [2 5]
 [3 6]]
Use code with caution.

7.38 Accept Two Matrices and Find Their Product

• Problem: Write a Python program to accept two matrices and find their product.
• Code:
python
import numpy as np

r1, c1 = [int(a) for a in input("Enter rows, cols for Matrix 1: ").split()]
r2, c2 = [int(a) for a in input("Enter rows, cols for Matrix 2: ").split()]

if c1 != r2:
    print("Multiplication is not possible")
else:
    s1 = input("Enter Matrix 1 elements: ")
    s2 = input("Enter Matrix 2 elements: ")
    m1 = np.reshape(np.matrix(s1), (r1, c1))
    m2 = np.reshape(np.matrix(s2), (r2, c2))
    print("Product Matrix:")
    print(m1 * m2)
Use code with caution.
• Output:
text
Enter rows, cols for Matrix 1: 2 2
Enter rows, cols for Matrix 2: 2 2
Enter Matrix 1 elements: 1 2 3 4
Enter Matrix 2 elements: 5 6 7 8
Product Matrix:
[[19 22]
 [43 50]]
Use code with caution.

=============================================================================================================================
**Chapter 8 — Strings and Characters**

+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON STRING INDEXING & IMMUTABILITY (CHAPTER 8) |
+-----------------------------------------------------------------------+

|  Forward Index :    0     1     2     3     4     5                   |
|                   +-----+-----+-----+-----+-----+-----+               |
|  String s      :  |  P  |  y  |  t  |  h  |  o  |  n  |               |
|                   +-----+-----+-----+-----+-----+-----+               |
|  Reverse Index :   -6    -5    -4    -3    -2    -1                   |
|                                                                       |
|  Immutability  :  s[0] = 'J'  ---> TypeError! (Strings cannot change) |
|  Modification  :  Create a new string via slicing/concatenation       |
|                   e.g., 'J' + s[1:]  --->  'Jython'                   |
+-----------------------------------------------------------------------+



8.1 Access Each Element of a String in Forward and Reverse Order Using a while Loop

• Problem: Write a Python program to access each element of a string in forward and reverse order using a while loop.
• Code:
python
s = "Core Python"
n = len(s)

print("Forward order:")
i = 0
while i < n:
    print(s[i], end=" ")
    i += 1
print()

print("Reverse order:")
i = n - 1
while i >= 0:
    print(s[i], end=" ")
    i -= 1
print()
Use code with caution.
• Output:
text
Forward order:
C o r e   P y t h o n 
Reverse order:
n o h t y P   e r o C 
Use code with caution.

8.2 Access Characters of a String Using a for Loop

• Problem: Write a Python program to access characters of a string using a for loop.
• Code:
python
s = "Core Python"

print("Forward order:")
for ch in s:
    print(ch, end=" ")
print()

print("Reverse order:")
for ch in s[::-1]:
    print(ch, end=" ")
print()
Use code with caution.
• Output:
text
Forward order:
C o r e   P y t h o n 
Reverse order:
n o h t y P   e r o C 
Use code with caution.

8.3 Check Whether a Substring Exists in a Main String

• Problem: Write a Python program to check whether a substring exists in a main string.
• Code:
python
main_str = input("Enter main string: ")
sub_str = input("Enter substring: ")

if sub_str in main_str:
    print(f"'{sub_str}' is found in the main string.")
else:
    print(f"'{sub_str}' is not found in the main string.")
Use code with caution.
• Output:
text
Enter main string: Welcome to Python programming
Enter substring: Python
'Python' is found in the main string.
Use code with caution.

8.4 Find the First Occurrence of a Substring in a Given String

• Problem: Write a Python program to find the first occurrence of a substring in a given string.
• Code:
python
main_str = input("Enter main string: ")
sub_str = input("Enter substring: ")

pos = main_str.find(sub_str, 0, len(main_str))
if pos == -1:
    print("Substring not found")
else:
    print("Found at position:", pos + 1)
Use code with caution.
• Output:
text
Enter main string: This is a book
Enter substring: is
Found at position: 3
Use code with caution.

8.5 Find the First Occurrence of a Substring Using index()

• Problem: Write a Python program to find the first occurrence of a substring using the index() method.
• Code:
python
main_str = input("Enter main string: ")
sub_str = input("Enter substring: ")

try:
    pos = main_str.index(sub_str, 0, len(main_str))
except ValueError:
    print("Substring not found")
else:
    print("Found at position:", pos + 1)
Use code with caution.
• Output:
text
Enter main string: This is a book
Enter substring: book
Found at position: 11
Use code with caution.

8.6 Display All Positions of a Substring in a Given String

• Problem: Write a Python program to display all positions of a substring in a given string.
• Code:
python
main_str = input("Enter main string: ")
sub_str = input("Enter substring: ")

i = 0
flag = False
n = len(main_str)

while i < n:
    pos = main_str.find(sub_str, i, n)
    if pos != -1:
        print("Found at position:", pos + 1)
        i = pos + 1
        flag = True
    else:
        i += 1

if not flag:
    print("Substring not found")
Use code with caution.
• Output:
text
Enter main string: This is a book
Enter substring: is
Found at position: 3
Found at position: 6
Use code with caution.

8.7 Another Version to Display All Positions of a Substring

• Problem: Write another version of the program to display all positions of a substring.
• Code:
python
main_str = input("Enter main string: ")
sub_str = input("Enter substring: ")

flag = False
pos = -1
n = len(main_str)

while True:
    pos = main_str.find(sub_str, pos + 1, n)
    if pos == -1:
        break
    print("Found at position:", pos + 1)
    flag = True

if not flag:
    print("Substring not found")
Use code with caution.
• Output:
text
Enter main string: banana
Enter substring: na
Found at position: 3
Found at position: 5
Use code with caution.

8.8 Accept and Display a Group of Numbers

• Problem: Write a Python program to accept and display a group of numbers.
• Code:
python
nums = input("Enter numbers separated by space: ")
lst = nums.split(' ')
for i in range(len(lst)):
    print(lst[i])
Use code with caution.
• Output:
text
Enter numbers separated by space: 10 20 30 40
10
20
30
40
Use code with caution.

8.9 Determine the Type of Character Entered by the User

• Problem: Write a Python program to determine the type of character entered by the user.
• Code:
python
s = input("Enter a character: ")
ch = s[0]

if ch.isalnum():
    print("It is an alphabet or numeric character.")
    if ch.isalpha():
        print("It is an alphabet.")
        if ch.isupper():
            print("It is an uppercase letter.")
        else:
            print("It is a lowercase letter.")
    else:
        print("It is a numeric digit.")
elif ch.isspace():
    print("It is a space/whitespace character.")
else:
    print("It may be a special character.")
Use code with caution.
• Output:
text
Enter a character: A
It is an alphabet or numeric character.
It is an alphabet.
It is an uppercase letter.
Use code with caution.

8.10 Sort a Group of Strings Alphabetically

• Problem: Write a Python program to sort a group of strings alphabetically.
• Code:
python
n = int(input("How many strings? "))
strings = []

for i in range(n):
    strings.append(input("Enter string: "))

sorted_strings = sorted(strings)
print("Sorted strings:")
for s in sorted_strings:
    print(s)
Use code with caution.
• Output:
text
How many strings? 3
Enter string: Mumbai
Enter string: Delhi
Enter string: Hyderabad
Sorted strings:
Delhi
Hyderabad
Mumbai
Use code with caution.

8.11 Search for the Position of a String in a Group of Strings

• Problem: Write a Python program to search for the position of a string in a group of strings.
• Code:
python
n = int(input("How many strings? "))
strings = []

for i in range(n):
    strings.append(input("Enter string: "))

target = input("Enter string to search: ")
found = False

for i in range(len(strings)):
    if target == strings[i]:
        print("Found at position:", i + 1)
        found = True

if not found:
    print("Not found")
Use code with caution.
• Output:
text
How many strings? 3
Enter string: Delhi
Enter string: Hyderabad
Enter string: Chennai
Enter string to search: Hyderabad
Found at position: 2
Use code with caution.

8.12 Find the Length of a String Without Using len()

• Problem: Write a Python program to find the length of a string without using the len() function.
• Code:
python
s = input("Enter a string: ")
count = 0
for ch in s:
    count += 1
print("Number of characters:", count)
Use code with caution.
• Output:
text
Enter a string: Python
Number of characters: 6
Use code with caution.

8.13 Find the Number of Words in a String

• Problem: Write a Python program to find the number of words in a string.
• Code:
python
s = input("Enter a sentence: ")
words = s.split()
print("Number of words:", len(words))
Use code with caution.
• Output:
text
Enter a sentence: Python is easy to learn
Number of words: 5
Use code with caution.

8.14 Insert a Substring into a String at a Particular Position

• Problem: Write a Python program to insert a substring into a string at a particular position.
• Code:
python
main_str = input("Enter main string: ")
sub_str = input("Enter substring to insert: ")
pos = int(input("Enter position number: "))

pos -= 1
result = main_str[:pos] + sub_str + main_str[pos:]
print("Resulting string:", result)
Use code with caution.
• Output:
text
Enter main string: It is summer
Enter substring to insert: hot 
Enter position number: 7
Resulting string: It is hot summer
Use code with caution.

=============================================================================================
**Chapter 9 — Functions (Part 1)**
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON FUNCTION ARGUMENTS & LEGB SCOPE (CHAPTER 9)|
+-----------------------------------------------------------------------+

|  1. Function Parameter Order:                                         |
|     def func(pos_arg, default_arg=10, *args, **kwargs):               |
|              |        |               |      |                        |
|              |        |               |      +-> Dict of extra k=v    |
|              |        |               +--------> Tuple of extra args  |
|              |        +------------------------> Optional value       |
|              +---------------------------------> Required by position |
|                                                                       |
|  2. Variable Lookup Order (LEGB Rule):                                |
|     [L] Local  -->  [E] Enclosing  -->  [G] Global  -->  [B] Built-in |
+-----------------------------------------------------------------------+


Chapter 9 — Functions (Part 1)


Core Functions & First-Class Objects


9.1 Function That Accepts Two Values and Finds Their Sum

• Problem: Write a function that accepts two values and finds their sum.
• Code:
python
def sum_vals(a, b):
    c = a + b
    print("Sum =", c)

sum_vals(10, 15)
sum_vals(1.5, 10.75)

Use code with caution.
• Output:
text
Sum = 25
Sum = 12.25
Use code with caution.

9.2 Return the Result from a Function

• Problem: Write a Python program to find the sum of two numbers and return the result from a function.
• Code:
python
def sum_vals(a, b):
    c = a + b
    return c

x = sum_vals(10, 15)
print("The sum is:", x)

Use code with caution.
• Output:
text
The sum is: 25
Use code with caution.

9.3 Test Whether a Number is Even or Odd

• Problem: Write a function to test whether a number is even or odd.
• Code:
python
def even_odd(num):
    if num % 2 == 0:
        print(num, "is even")
    else:
        print(num, "is odd")

even_odd(12)
even_odd(13)

Use code with caution.
• Output:
text
12 is even
13 is odd
Use code with caution.

9.4 Calculate the Factorial of a Number

• Problem: Write a Python program to calculate the factorial of a number.
• Code:
python
def fact(n):
    prod = 1
    while n >= 1:
        prod *= n
        n -= 1
    return prod

for i in range(1, 6):
    print(f"Factorial of {i} is {fact(i)}")

Use code with caution.
• Output:
text
Factorial of 1 is 1
Factorial of 2 is 2
Factorial of 3 is 6
Factorial of 4 is 24
Factorial of 5 is 120
Use code with caution.

9.5 Check Whether a Given Number is Prime

• Problem: Write a Python function to check whether a given number is prime.
• Code:
python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

num = int(input("Enter a number: "))
if is_prime(num):
    print(num, "is prime")
else:
    print(num, "is not prime")

Use code with caution.
• Output:
text
Enter a number: 11
11 is prime
Use code with caution.

9.6 Generate Prime Numbers Using a Prime-Testing Function

• Problem: Write a Python program to generate prime numbers using a function that tests whether a number is prime.
• Code:
python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

num = int(input("How many primes do you want? "))
i = 2
c = 1
while True:
    if is_prime(i):
        print(i, end=" ")
        c += 1
    i += 1
    if c > num:
        break
print()

Use code with caution.
• Output:
text
How many primes do you want? 6
2 3 5 7 11 13 
Use code with caution.

9.7 Demonstrate How a Function Can Return Two Values

• Problem: Write a Python program to demonstrate how a function can return two values.
• Code:
python
def sum_sub(a, b):
    c = a + b
    d = a - b
    return c, d

x, y = sum_sub(10, 5)
print("Result of addition:", x)
print("Result of subtraction:", y)

Use code with caution.
• Output:
text
Result of addition: 15
Result of subtraction: 5
Use code with caution.

9.8 Return Addition, Subtraction, Multiplication, and Division Results

• Problem: Write a function that returns the results of addition, subtraction, multiplication, and division.
• Code:
python
def calc(a, b):
    return a + b, a - b, a * b, a / b

results = calc(10, 5)
print("Results tuple:", results)
for r in results:
    print(r, end=" ")
print()

Use code with caution.
• Output:
text
Results tuple: (15, 5, 50, 2.0)
15 5 50 2.0 
Use code with caution.

9.9 Assign a Function to a Variable

• Problem: Write a Python program to assign a function to a variable.
• Code:
python
def display(s):
    return "Hai " + s

x = display("Krishna")
print(x)

Use code with caution.
• Output:
text
Hai Krishna
Use code with caution.

9.10 Define a Function Inside Another Function

• Problem: Write a Python program to define a function inside another function.
• Code:
python
def display(s):
    def message():
        return "How are U? "
    result = message() + s
    return result

print(display("Krishna"))

Use code with caution.
• Output:
text
How are U? Krishna
Use code with caution.

9.11 Pass a Function as a Parameter to Another Function

• Problem: Write a Python program to pass a function as a parameter to another function.
• Code:
python
def display(fun):
    return "Hai " + fun

def message():
    return "How are U? "

print(display(message()))

Use code with caution.
• Output:
text
Hai How are U? 
Use code with caution.

9.12 Demonstrate How a Function Can Return Another Function

• Problem: Write a Python program to demonstrate how a function can return another function.
• Code:
python
def display():
    def message():
        return "How are U?"
    return message

fun = display()
print(fun())

Use code with caution.
• Output:
text
How are U?
Use code with caution.

Object Passing, Arguments & Scope


9.13 Pass an Integer to a Function and Modify It

• Problem: Write a Python program to pass an integer to a function and modify it.
• Code:
python
def modify(x):
    x = 15
    print("Inside function:", x, id(x))

x = 10
modify(x)
print("Outside function:", x, id(x))

Use code with caution.
• Output:
text
Inside function: 15 140712345678992
Outside function: 10 140712345678832
Use code with caution.

9.14 Pass a List to a Function and Modify It

• Problem: Write a Python program to pass a list to a function and modify it.
• Code:
python
def modify(lst):
    lst.append(9)
    print("Inside function:", lst, id(lst))

lst = [1, 2, 3, 4]
modify(lst)
print("Outside function:", lst, id(lst))

Use code with caution.
• Output:
text
Inside function: [1, 2, 3, 4, 9] 2345678901248
Outside function: [1, 2, 3, 4, 9] 2345678901248
Use code with caution.

9.15 Creating a New Object Inside a Function Does Not Modify Outside Object

• Problem: Write a Python program to demonstrate that creating a new object inside a function does not modify the outside object.
• Code:
python
def modify(lst):
    lst = [10, 11, 12]
    print("Inside function:", lst, id(lst))

lst = [1, 2, 3, 4]
modify(lst)
print("Outside function:", lst, id(lst))

Use code with caution.
• Output:
text
Inside function: [10, 11, 12] 2345678905600
Outside function: [1, 2, 3, 4] 2345678901248
Use code with caution.

9.16 Demonstrate Positional Arguments

• Problem: Write a Python program to demonstrate positional arguments.
• Code:
python
def attach(s1, s2):
    s3 = s1 + s2
    print("Total string:", s3)

attach("New", "York")

Use code with caution.
• Output:
text
Total string: NewYork
Use code with caution.

9.17 Demonstrate Keyword Arguments

• Problem: Write a Python program to demonstrate keyword arguments.
• Code:
python
def grocery(item, price):
    print(f"Item = {item}")
    print(f"Price = {price:.2f}")

grocery(item="Sugar", price=50.75)
grocery(price=88.00, item="Oil")

Use code with caution.
• Output:
text
Item = Sugar
Price = 50.75
Item = Oil
Price = 88.00
Use code with caution.

9.18 Demonstrate Default Arguments

• Problem: Write a Python program to demonstrate default arguments.
• Code:
python
def grocery(item, price=40.00):
    print(f"Item = {item}")
    print(f"Price = {price:.2f}")

grocery(item="Sugar", price=50.75)
grocery(item="Sugar")

Use code with caution.
• Output:
text
Item = Sugar
Price = 50.75
Item = Sugar
Price = 40.00
Use code with caution.

9.19 Demonstrate Variable-Length Arguments (*args)

• Problem: Write a Python program to demonstrate variable-length arguments.
• Code:
python
def add(farg, *args):
    print("Formal argument =", farg)
    total = 0
    for i in args:
        total += i
    print("Sum of all numbers =", farg + total)

add(5, 10)
add(5, 10, 20, 30)

Use code with caution.
• Output:
text
Formal argument = 5
Sum of all numbers = 15
Formal argument = 5
Sum of all numbers = 65
Use code with caution.

9.20 Demonstrate Keyword Variable-Length Arguments (**kwargs)

• Problem: Write a Python program to demonstrate keyword variable-length arguments.
• Code:
python
def display(farg, **kwargs):
    print("Formal argument =", farg)
    for x, y in kwargs.items():
        print(f"key = {x}, value = {y}")

display(5, rno=10)
print("---")
display(5, rno=10, name="Prakash")

Use code with caution.
• Output:
text
Formal argument = 5
key = rno, value = 10
---
Formal argument = 5
key = rno, value = 10
key = name, value = Prakash
Use code with caution.

9.21 Understand Global and Local Variables

• Problem: Write a Python program to understand global and local variables.
• Code:
python
a = 1

def myfunction():
    b = 2
    print("a =", a)
    print("b =", b)

myfunction()
print("Global a =", a)

Use code with caution.
• Output:
text
a = 1
b = 2
Global a = 1
Use code with caution.

9.22 Access and Modify a Global Variable Inside a Function

• Problem: Write a Python program to access and modify a global variable inside a function.
• Code:
python
a = 1

def myfunction():
    global a
    print("global a =", a)
    a = 2
    print("modified a =", a)

myfunction()
print("global a outside =", a)

Use code with caution.
• Output:
text
global a = 1
modified a = 2
global a outside = 2
Use code with caution.

9.23 Get a Copy of a Global Variable Inside a Function (globals())

• Problem: Write a Python program to get a copy of a global variable inside a function and work with it.
• Code:
python
a = 1

def myfunction():
    a = 2
    x = globals()['a']
    print("global var a =", x)
    print("local var a =", a)

myfunction()
print("global var a =", a)

Use code with caution.
• Output:
text
global var a = 1
local var a = 2
global var a = 1
Use code with caution.

9.24 Accept a Group of Numbers and Find Their Total and Average

• Problem: Write a function to accept a group of numbers and find their total and average.
• Code:
python
def calculate(lst):
    n = len(lst)
    total = sum(lst)
    avg = total / n
    return total, avg

nums = [int(x) for x in input("Enter numbers separated by space: ").split()]
t, a = calculate(nums)
print("Total:", t)
print(f"Average: {a:.2f}")

Use code with caution.
• Output:
text
Enter numbers separated by space: 10 20 30 40
Total: 100
Average: 25.00
Use code with caution.

9.25 Function to Display a Group of Strings

• Problem: Write a function to display a group of strings.
• Code:
python
def display(lst):
    for i in lst:
        print(i)

names = [x.strip() for x in input("Enter strings separated by comma: ").split(',')]
display(names)

Use code with caution.
• Output:
text
Enter strings separated by comma: Ravi, Sita, Geeta
Ravi
Sita
Geeta
Use code with caution.

Recursion


9.26 Calculate Factorial Using Recursion

• Problem: Write a Python program to calculate factorial using recursion.
• Code:
python
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

for i in range(1, 6):
    print(f"Factorial of {i} is {factorial(i)}")

Use code with caution.
• Output:
text
Factorial of 1 is 1
Factorial of 2 is 2
Factorial of 3 is 6
Factorial of 4 is 24
Factorial of 5 is 120
Use code with caution.

9.27 Solve the Tower of Hanoi Problem

• Problem: Write a Python program to solve the Tower of Hanoi problem.
• Code:
python
def towers(n, a, c, b):
    if n == 1:
        print(f"Move disk 1 from pole {a} to pole {c}")
    else:
        towers(n - 1, a, b, c)
        print(f"Move disk {n} from pole {a} to pole {c}")
        towers(n - 1, b, c, a)

n = int(input("Enter number of disks: "))
towers(n, 'A', 'C', 'B')

Use code with caution.
• Output:
text
Enter number of disks: 3
Move disk 1 from pole A to pole C
Move disk 2 from pole A to pole B
Move disk 1 from pole C to pole B
Move disk 3 from pole A to pole C
Move disk 1 from pole B to pole A
Move disk 2 from pole B to pole C
Move disk 1 from pole A to pole C
Use code with caution.

================================================================================================================================
**Chapter 9 — Functions (Part 2: Lambda Functions, Decorators, Generators, Modules & Packages — Programs 9.28 to 9.48) **

ASCII
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — DECORATORS, GENERATORS & MODULES (CHAPTER 9.2)    |
+-----------------------------------------------------------------------+

|  1. Decorator Flow (@decor):                                          |
|     num()  --->  [ decor(num) ]  --->  inner() wraps & modifies       |
|      10          adds +2               returns 12                     |
|                                                                       |
|  2. Generator (yield vs return):                                      |
|     return -> Terminates function & destroys local state              |
|     yield  -> Pauses function, saves state & resumes on next()        |
|                                                                       |
|  3. __name__ Variable:                                                |
|     Run directly   : __name__ == '__main__'                           |
|     Imported module: __name__ == '<module_name>'                      |
+-----------------------------------------------------------------------+
Use code with caution.

Chapter 9 — Functions (Part 2)


Lambda Functions


9.28 Lambda Function That Returns the Square of a Number

• Problem: Write a Python program to create a lambda function that returns the square of a number.
• Code:python
f = lambda x: x * x
value = f(5)
print("Square of 5 =", value)
Use code with caution.
• Output:text
Square of 5 = 25
Use code with caution.

9.29 Lambda Function to Calculate the Sum of Two Numbers

• Problem: Write a lambda function to calculate the sum of two numbers.
• Code:python
f = lambda x, y: x + y
result = f(1.55, 10)
print("Sum =", result)
Use code with caution.
• Output:text
Sum = 11.55
Use code with caution.

9.30 Lambda Function to Find the Bigger of Two Numbers

• Problem: Write a lambda function to find the bigger of two numbers.
• Code:python
max_val = lambda x, y: x if x > y else y
a, b = [int(n) for n in input("Enter two numbers: ").split()]
print("Bigger number =", max_val(a, b))
Use code with caution.
• Output:text
Enter two numbers: 10 25
Bigger number = 25
Use code with caution.

9.31 Filter Even Numbers from a List Using filter()

• Problem: Write a Python program using filter() to filter even numbers from a list.
• Code:python
def is_even(x):
    return x % 2 == 0

lst = [10, 23, 45, 46, 70, 99]
lst1 = list(filter(is_even, lst))
print("Even numbers:", lst1)
Use code with caution.
• Output:text
Even numbers: [10, 46, 70]
Use code with caution.

9.32 Lambda Function That Returns Even Numbers from a List

• Problem: Write a lambda function that returns even numbers from a list.
• Code:python
lst = [10, 23, 45, 46, 70, 99]
lst1 = list(filter(lambda x: (x % 2 == 0), lst))
print("Even numbers:", lst1)
Use code with caution.
• Output:text
Even numbers: [10, 46, 70]
Use code with caution.

9.33 Find Squares of Elements in a List Using map()

• Problem: Write a Python program to find squares of elements in a list.
• Code:python
def squares(x):
    return x * x

lst = [1, 2, 3, 4, 5]
lst1 = list(map(squares, lst))
print("Squares:", lst1)
Use code with caution.
• Output:text
Squares: [1, 4, 9, 16, 25]
Use code with caution.

9.34 Lambda Function to Return Squares of Elements in a List

• Problem: Write a lambda function to return squares of elements in a list.
• Code:python
lst = [1, 2, 3, 4, 5]
lst1 = list(map(lambda x: x * x, lst))
print("Squares:", lst1)
Use code with caution.
• Output:text
Squares: [1, 4, 9, 16, 25]
Use code with caution.

9.35 Find Products of Elements of Two Different Lists Using Lambda

• Problem: Write a Python program to find the products of elements of two different lists using lambda.
• Code:python
lst1 = [1, 2, 3, 4, 5]
lst2 = [10, 20, 30, 40, 50]
lst3 = list(map(lambda x, y: x * y, lst1, lst2))
print("Products:", lst3)
Use code with caution.
• Output:text
Products: [10, 40, 90, 160, 250]
Use code with caution.

9.36 Lambda Function to Calculate Products of Elements of a List (reduce())

• Problem: Write a lambda function to calculate products of elements of a list.
• Code:python
from functools import reduce

lst = [1, 2, 3, 4, 5]
result = reduce(lambda x, y: x * y, lst)
print("Cumulative product:", result)
Use code with caution.
• Output:text
Cumulative product: 120
Use code with caution.

Decorators


9.37 Decorator to Increase the Value Returned by a Function by 2

• Problem: Write a decorator to increase the value returned by a function by 2.
• Code:python
def decor(fun):
    def inner():
        value = fun()
        return value + 2
    return inner

def num():
    return 10

result_fun = decor(num)
print(result_fun())
Use code with caution.
• Output:text
12
Use code with caution.

9.38 Apply a Decorator to a Function Using @

• Problem: Write a Python program to apply a decorator to a function using the @ symbol.
• Code:python
def decor(fun):
    def inner():
        value = fun()
        return value + 2
    return inner

@decor
def num():
    return 10

print(num())
Use code with caution.
• Output:text
12
Use code with caution.

9.39 Create Two Decorators

• Problem: Write a Python program to create two decorators.
• Code:python
def decor(fun):
    def inner():
        value = fun()
        return value + 2
    return inner

def decor1(fun):
    def inner():
        value = fun()
        return value * 2
    return inner

def num():
    return 10

result_fun = decor(decor1(num))
print(result_fun())
Use code with caution.
• Output:text
22
Use code with caution.

9.40 Apply Two Decorators to the Same Function Using @

• Problem: Write a Python program to apply two decorators to the same function using @.
• Code:python
def decor(fun):
    def inner():
        value = fun()
        return value + 2
    return inner

def decor1(fun):
    def inner():
        value = fun()
        return value * 2
    return inner

@decor
@decor1
def num():
    return 10

print(num())
Use code with caution.
• Output:text
22
Use code with caution.

Generators


9.41 Generator That Returns a Sequence of Numbers from x to y

• Problem: Write a Python program to create a generator that returns a sequence of numbers from x to y.
• Code:python
def mygen(x, y):
    while x <= y:
        yield x
        x += 1

g = mygen(5, 10)
for i in g:
    print(i, end=" ")
print()
Use code with caution.
• Output:text
5 6 7 8 9 10 
Use code with caution.

9.42 Generator That Returns Characters from A to C

• Problem: Write a generator that returns characters from A to C.
• Code:python
def mygen():
    yield 'A'
    yield 'B'
    yield 'C'

g = mygen()
print(next(g))
print(next(g))
print(next(g))
Use code with caution.
• Output:text
A
B
C
Use code with caution.

Modules and Packages


9.43 Calculate Gross Salary and Net Salary of an Employee (Module + Main)

• Problem: Write a Python program to calculate the gross salary and net salary of an employee.
• Code:python
# Save as employee.py
def da(basic):
    return basic * 80 / 100

def hra(basic):
    return basic * 15 / 100

def pf(basic):
    return basic * 12 / 100

def itax(gross):
    return gross * 0.1

# Main script (salary_calc.py)
# from employee import *
basic = float(input("Enter basic salary: "))
gross = basic + da(basic) + hra(basic)
print(f"Your gross salary: {gross:.2f}")
net = gross - pf(basic) - itax(gross)
print(f"Your net salary: {net:.2f}")
Use code with caution.
• Output:text
Enter basic salary: 10000
Your gross salary: 19500.00
Your net salary: 16350.00
Use code with caution.

9.44 Create a Module Containing Functions (arith.py)

• Problem: Write a Python program to create a module containing functions.
• Code:python
# Save this file as arith.py
def add(x, y):
    z = x + y
    print("Sum of two numbers =", z)

def sub(x, y):
    z = x - y
    return z
Use code with caution.
• Output:text
# Module file arith.py saved successfully (produces output when imported)
Use code with caution.

9.45 Import and Use the arith.py Module

• Problem: Write a Python program to import and use the arith.py module.
• Code:python
import arith

arith.add(10, 22)
result = arith.sub(10, 22)
print("Result of subtraction =", result)
Use code with caution.
• Output:text
Sum of two numbers = 32
Result of subtraction = -12
Use code with caution.

9.46 Use a Module Belonging to a Package

• Problem: Write a Python program showing how to use a module belonging to a package.
• Code:python
# Folder structure:
# mypack/
#   __init__.py
#   arith.py  (contains add and sub functions)

import mypack.arith

mypack.arith.add(10, 22)
res = mypack.arith.sub(10, 22)
print("Result of subtraction =", res)
Use code with caution.
• Output:text
Sum of two numbers = 32
Result of subtraction = -12
Use code with caution.

9.47 Program Using the __name__ Variable (one.py)

• Problem: Write a Python program using the name variable.
• Code:python
# Save this file as one.py
def display():
    print("Hello Python!")

if __name__ == '__main__':
    display()
    print("This code is run as a program")
else:
    print("This code is run as a module")
Use code with caution.
• Output:text
# When running python one.py directly:
Hello Python!
This code is run as a program
Use code with caution.

9.48 Import the Previous Python Program as a Module (two.py)

• Problem: Write a Python program that imports the previous Python program as a module.
• Code:python
# Save this file as two.py
import one

one.display()
Use code with caution.
• Output:text
# When running python two.py:
This code is run as a module
Hello Python!
Use code with caution.


Use code with caution.
===============================================================================================================
**Chapter 10 — Lists and Tuples**

ASCII
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON LISTS VS. TUPLES (CHAPTER 10)              |
+-----------------------------------------------------------------------+

|  LIST  [ 10, 20, 30 ]  --->  MUTABLE   (Can append, insert, pop, sort)|
|  TUPLE ( 10, 20, 30 )  --->  IMMUTABLE (Fixed size; faster lookup)    |
|                                                                       |
|  Modifying a Tuple (Insert / Replace / Delete):                       |
|  Original Tuple  --->  Slice [:pos] + New_Tuple + Slice [pos:]        |
|  (10, 20, 40)    --->  (10, 20)     + (30,)     + (40,) = (10,20,30,40)|
+-----------------------------------------------------------------------+
10.1 Create Lists Containing Different Types of Elements

• Problem: Write a Python program to create lists containing different types of elements.
• Code:
python
num = [10, 20, 30, 40, 50]
print("Total list:", num)
print("First = %d, Last = %d" % (num[0], num[4]))

names = ["Raju", "Vani", "Gopal", "Laxmi"]
print("Names list:", names)
print("First = %s, Last = %s" % (names[0], names[3]))

mixed = [10, 20, 10.5, 2.55, "Ganesh", "Vishnu"]
print("Mixed list:", mixed)
Use code with caution.
• Output:
text
Total list: [10, 20, 30, 40, 50]
First = 10, Last = 50
Names list: ['Raju', 'Vani', 'Gopal', 'Laxmi']
First = Raju, Last = Laxmi
Mixed list: [10, 20, 10.5, 2.55, 'Ganesh', 'Vishnu']
Use code with caution.

10.2 Create Lists Using the range() Function

• Problem: Write a Python program to create lists using the range() function.
• Code:
python
list1 = list(range(10))
print("0 to 9:", list1)

list2 = list(range(5, 10))
print("5 to 9:", list2)

list3 = list(range(5, 10, 2))
print("5 to 9 step 2:", list3)
Use code with caution.
• Output:
text
0 to 9: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
5 to 9: [5, 6, 7, 8, 9]
5 to 9 step 2: [5, 7, 9]
Use code with caution.

10.3 Access List Elements Using Loops

• Problem: Write a Python program to access list elements using loops.
• Code:
python
lst = [10, 20, 30, 40, 50]

print("Using while loop:")
i = 0
while i < len(lst):
    print(lst[i], end=" ")
    i += 1
print()

print("Using for loop:")
for item in lst:
    print(item, end=" ")
print()
Use code with caution.
• Output:
text
Using while loop:
10 20 30 40 50 
Using for loop:
10 20 30 40 50 
Use code with caution.

10.4 Display List Elements in Reverse Order

• Problem: Write a Python program to display list elements in reverse order.
• Code:
python
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]

print("In reverse order (while loop):")
i = len(days) - 1
while i >= 0:
    print(days[i])
    i -= 1

print("\nIn reverse order (negative indexing):")
i = -1
while i >= -len(days):
    print(days[i])
    i -= 1
Use code with caution.
• Output:
text
In reverse order (while loop):
Thursday
Wednesday
Tuesday
Monday
Sunday

In reverse order (negative indexing):
Thursday
Wednesday
Tuesday
Monday
Sunday
Use code with caution.

10.5 Demonstrate List-Processing Methods

• Problem: Write a Python program to demonstrate list-processing methods.
• Code:
python
num = [10, 20, 30, 40, 50]
print("Length of list:", len(num))

num.append(60)
print("After append(60):", num)

num.insert(0, 5)
print("After insert(0, 5):", num)

num1 = num.copy()
print("Copied list num1:", num1)

num.extend(num1)
print("After extend(num1):", num)

print("Count of 50:", num.count(50))

num.remove(50)
print("After remove(50):", num)

num.pop()
print("After pop():", num)

num.sort()
print("After sort():", num)

num.reverse()
print("After reverse():", num)

num.clear()
print("After clear():", num)
Use code with caution.
• Output:
text
Length of list: 5
After append(60): [10, 20, 30, 40, 50, 60]
After insert(0, 5): [5, 10, 20, 30, 40, 50, 60]
Copied list num1: [5, 10, 20, 30, 40, 50, 60]
After extend(num1): [5, 10, 20, 30, 40, 50, 60, 5, 10, 20, 30, 40, 50, 60]
Count of 50: 2
After remove(50): [5, 10, 20, 30, 40, 60, 5, 10, 20, 30, 40, 50, 60]
After pop(): [5, 10, 20, 30, 40, 60, 5, 10, 20, 30, 40, 50]
After sort(): [5, 5, 10, 10, 20, 20, 30, 30, 40, 40, 50, 60]
After reverse(): [60, 50, 40, 40, 30, 30, 20, 20, 10, 10, 5, 5]
After clear(): []
Use code with caution.

10.6 Find the Maximum and Minimum Elements in a List

• Problem: Write a Python program to find the maximum and minimum elements in a list.
• Code:
python
x = [int(i) for i in input("Enter numbers separated by space: ").split()]

big = x[0]
small = x[0]

for i in range(1, len(x)):
    if x[i] > big:
        big = x[i]
    if x[i] < small:
        small = x[i]

print("Maximum is:", big)
print("Minimum is:", small)
Use code with caution.
• Output:
text
Enter numbers separated by space: 20 10 5 45 30
Maximum is: 45
Minimum is: 5
Use code with caution.

10.7 Sort List Elements Using Bubble Sort

• Problem: Write a Python program to sort list elements using bubble sort.
• Code:
python
x = [int(i) for i in input("Enter numbers separated by space: ").split()]
n = len(x)

for i in range(n - 1):
    for j in range(n - 1 - i):
        if x[j] > x[j + 1]:
            x[j], x[j + 1] = x[j + 1], x[j]

print("Sorted list:", x)
Use code with caution.
• Output:
text
Enter numbers separated by space: 40 10 50 20 30
Sorted list: [10, 20, 30, 40, 50]
Use code with caution.

10.8 Find How Many Times an Element Occurs in a List

• Problem: Write a Python program to find how many times an element occurs in a list.
• Code:
python
x = [int(i) for i in input("Enter numbers separated by space: ").split()]
y = int(input("Enter element to count: "))

c = 0
for i in x:
    if y == i:
        c += 1

print(f"{y} is found {c} times.")
Use code with caution.
• Output:
text
Enter numbers separated by space: 10 20 10 30 10 40
Enter element to count: 10
10 is found 3 times.
Use code with caution.

10.9 Find Common Elements in Two Lists

• Problem: Write a Python program to find common elements in two lists.
• Code:
python
scholar1 = ["Vinay", "Krishna", "Saraswathi", "Govind"]
scholar2 = ["Rosy", "Govind", "Tanusree", "Vinay", "Vishal"]

s1 = set(scholar1)
s2 = set(scholar2)
common = list(s1.intersection(s2))

print("Common elements:", common)
Use code with caution.
• Output:
text
Common elements: ['Vinay', 'Govind']
Use code with caution.

10.10 Create a List Containing Employee Data and Retrieve Details of a Particular Employee

• Problem: Write a Python program to create a list containing employee data and retrieve details of a particular employee.
• Code:
python
emp = []
n = int(input("How many employees? "))

for i in range(n):
    emp_id = int(input("Enter id: "))
    emp.append(emp_id)
    name = input("Enter name: ")
    emp.append(name)
    sal = float(input("Enter salary: "))
    emp.append(sal)

print("The list is created with employee data.")
search_id = int(input("Enter employee id to search: "))

for i in range(0, len(emp), 3):
    if search_id == emp[i]:
        print(f"Id = {emp[i]}, Name = {emp[i+1]}, Salary = {emp[i+2]:.2f}")
        break
else:
    print("Employee ID not found.")
Use code with caution.
• Output:
text
How many employees? 2
Enter id: 101
Enter name: Suresh
Enter salary: 45000
Enter id: 102
Enter name: Priya
Enter salary: 52000
The list is created with employee data.
Enter employee id to search: 102
Id = 102, Name = Priya, Salary = 52000.00
Use code with caution.

10.11 Create a Nested List and Display Its Elements

• Problem: Write a Python program to create a nested list and display its elements.
• Code:
python
a = [80, 90]
b = [10, 20, 30, a]

print("Total list:", b)
print("First element:", b[0])
print("Nested list:", b[3])
for x in b[3]:
    print(x)
Use code with caution.
• Output:
text
Total list: [10, 20, 30, [80, 90]]
First element: 10
Nested list: [80, 90]
80
90
Use code with caution.

10.12 Retrieve and Display Elements from a Matrix

• Problem: Write a Python program to retrieve and display elements from a matrix.
• Code:
python
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print("Display row by row:")
for r in mat:
    print(r)

print("\nDisplay each column in row 0:")
for c in mat[0]:
    print(c, end=" ")
print()

print("\nDisplay all elements in matrix form:")
for i in range(len(mat)):
    for j in range(len(mat[i])):
        print(mat[i][j], end=" ")
    print()
Use code with caution.
• Output:
text
Display row by row:
[1, 2, 3]
[4, 5, 6]
[7, 8, 9]

Display each column in row 0:
1 2 3 

Display all elements in matrix form:
1 2 3 
4 5 6 
7 8 9 
Use code with caution.

10.13 Add Two Matrices Using Lists

• Problem: Write a Python program to add two matrices using lists.
• Code:
python
m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
m2 = [[1, 1, 1], [2, 2, 2], [3, 3, 3]]
m3 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

for i in range(3):
    for j in range(3):
        m3[i][j] = m1[i][j] + m2[i][j]

print("Sum Matrix:")
for row in m3:
    for val in row:
        print(val, end="\t")
    print()
Use code with caution.
• Output:
text
Sum Matrix:
2	3	4	
6	7	8	
10	11	12	
Use code with caution.

10.14 Accept Tuple Elements and Find Their Sum and Average

• Problem: Write a Python program to accept tuple elements and find their sum and average.
• Code:
python
num = eval(input("Enter elements in () as a tuple: "))
total = 0
n = len(num)

for i in range(n):
    total += num[i]

print("Sum of numbers:", total)
print("Average of numbers:", total / n)
Use code with caution.
• Output:
text
Enter elements in () as a tuple: (10, 20, 30, 40)
Sum of numbers: 100
Average of numbers: 25.0
Use code with caution.

10.15 Find the First Occurrence of an Element in a Tuple

• Problem: Write a Python program to find the first occurrence of an element in a tuple.
• Code:
python
tpl = tuple(int(x) for x in input("Enter elements separated by commas: ").split(','))
print("Tuple:", tpl)

ele = int(input("Enter element to search: "))
try:
    pos = tpl.index(ele)
    print("Element position no:", pos + 1)
except ValueError:
    print("Element not found in tuple")
Use code with caution.
• Output:
text
Enter elements separated by commas: 10, 20, 30, 20, 40
Tuple: (10, 20, 30, 20, 40)
Enter element to search: 20
Element position no: 2
Use code with caution.

10.16 Sort a Tuple Containing Nested Tuples

• Problem: Write a Python program to sort a tuple containing nested tuples.
• Code:
python
emp = ((10, "Vijay", 9000.90),
       (20, "Nihaar", 5500.75),
       (30, "Vanaja", 8900.00),
       (40, "Kiran", 5000.00))

print("Sorted by ID:", sorted(emp))
print("Sorted by Name:", sorted(emp, key=lambda x: x[1]))
print("Sorted by Salary:", sorted(emp, key=lambda x: x[2]))
Use code with caution.
• Output:
text
Sorted by ID: [(10, 'Vijay', 9000.9), (20, 'Nihaar', 5500.75), (30, 'Vanaja', 8900.0), (40, 'Kiran', 5000.0)]
Sorted by Name: [(40, 'Kiran', 5000.0), (20, 'Nihaar', 5500.75), (30, 'Vanaja', 8900.0), (10, 'Vijay', 9000.9)]
Sorted by Salary: [(40, 'Kiran', 5000.0), (20, 'Nihaar', 5500.75), (30, 'Vanaja', 8900.0), (10, 'Vijay', 9000.9)]
Use code with caution.

10.17 Insert a New Element into a Tuple at a Specified Position

• Problem: Write a Python program to insert a new element into a tuple at a specified position.
• Code:
python
names = ('Vishnu', 'Anupama', 'Lakshmi', 'Bhanu')
print("Original tuple:", names)

lst = [input("Enter a new name: ")]
new = tuple(lst)
pos = int(input("Enter position no: "))

names1 = names[0:pos - 1]
names1 = names1 + new
names = names1 + names[pos - 1:]
print("Modified tuple:", names)
Use code with caution.
• Output:
text
Original tuple: ('Vishnu', 'Anupama', 'Lakshmi', 'Bhanu')
Enter a new name: Ganesh
Enter position no: 2
Modified tuple: ('Vishnu', 'Ganesh', 'Anupama', 'Lakshmi', 'Bhanu')
Use code with caution.

10.18 Modify or Replace an Element of a Tuple

• Problem: Write a Python program to modify or replace an element of a tuple.
• Code:
python
num = (10, 20, 30, 40, 50)
print("Original tuple:", num)

lst = [int(input("Enter a new element: "))]
new = tuple(lst)
pos = int(input("Enter position no: "))

num1 = num[0:pos - 1]
num1 = num1 + new
num = num1 + num[pos:]
print("Modified tuple:", num)
Use code with caution.
• Output:
text
Original tuple: (10, 20, 30, 40, 50)
Enter a new element: 99
Enter position no: 3
Modified tuple: (10, 20, 99, 40, 50)
Use code with caution.

10.19 Delete an Element from a Particular Position in a Tuple

• Problem: Write a Python program to delete an element from a particular position in a tuple.
• Code:
python
num = (10, 20, 30, 40, 50)
print("Original tuple:", num)

pos = int(input("Enter position no to delete: "))
num1 = num[0:pos - 1]
num = num1 + num[pos:]
print("After deletion:", num)
Use code with caution.
• Output:
text
Original tuple: (10, 20, 30, 40, 50)
Enter position no to delete: 2
After deletion: (10, 30, 40, 50)
Use code with caution.

===============================================================================================================
**Chapter 11 — Dictionaries (all 12 programs) and Chapter 13 — Classes and Objects**
ASCII
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON DICTIONARIES & HASH MAPPING (CHAPTER 11)   |
+-----------------------------------------------------------------------+

|  Dictionary:  d = {'Name': 'Chandra', 'Id': 200, 'Salary': 9050.00}   |
|                                                                       |
|  Keys (Unique, Immutable)  ------->   Values (Any Data Type)          |
|  'Name'                    ------->   'Chandra'                       |
|  'Id'                      ------->   200                             |
|  'Salary'                  ------->   9050.00                         |
|                                                                       |
|  Core Methods:                                                        |
|  d.keys()   -> dict_keys(['Name', 'Id', 'Salary'])                    |
|  d.values() -> dict_values(['Chandra', 200, 9050.0])                  |
|  d.items()  -> dict_items([('Name', 'Chandra'), ('Id', 200), ...])    |
+-----------------------------------------------------------------------+
Use code with caution.

Chapter 11 — Dictionaries


11.1 Create a Dictionary Containing Employee Details and Retrieve Values Using Keys

• Problem: Write a Python program to create a dictionary containing employee details and retrieve values using keys.
• Code:python
emp = {'Name': 'Chandra', 'Id': 200, 'Salary': 9050.00}
print("Name of employee =", emp['Name'])
print("Id number =", emp['Id'])
print("Salary =", emp['Salary'])
Use code with caution.
• Output:text
Name of employee = Chandra
Id number = 200
Salary = 9050.0
Use code with caution.

11.2 Retrieve Keys, Values, and Key-Value Pairs from a Dictionary

• Problem: Write a Python program to retrieve keys, values, and key-value pairs from a dictionary.
• Code:python
d = {'Name': 'Chandra', 'Id': 200, 'Salary': 9050.00}
print("Dictionary:", d)
print("Keys:", d.keys())
print("Values:", d.values())
print("Items:", d.items())
Use code with caution.
• Output:text
Dictionary: {'Name': 'Chandra', 'Id': 200, 'Salary': 9050.0}
Keys: dict_keys(['Name', 'Id', 'Salary'])
Values: dict_values(['Chandra', 200, 9050.0])
Items: dict_items([('Name', 'Chandra'), ('Id', 200), ('Salary', 9050.0)])
Use code with caution.

11.3 Create a Dictionary and Find the Sum of Its Values

• Problem: Write a Python program to create a dictionary and find the sum of its values.
• Code:python
d = eval(input("Enter elements in {}: "))
total = sum(d.values())
print("Sum of values in the dictionary:", total)
Use code with caution.
• Output:text
Enter elements in {}: {'A': 10, 'B': 20, 'C': 30}
Sum of values in the dictionary: 60
Use code with caution.

11.4 Create a Dictionary from Keyboard Input and Display Its Elements

• Problem: Write a Python program to create a dictionary from keyboard input and display its elements.
• Code:python
x = {}
n = int(input("How many elements? "))

for i in range(n):
    k = input("Enter key: ")
    v = int(input("Enter its value: "))
    x.update({k: v})

print("The dictionary is:", x)
Use code with caution.
• Output:text
How many elements? 3
Enter key: Math
Enter its value: 95
Enter key: Physics
Enter its value: 88
Enter key: Chemistry
Enter its value: 92
The dictionary is: {'Math': 95, 'Physics': 88, 'Chemistry': 92}
Use code with caution.

11.5 Create a Dictionary Containing Cricket Players and Their Scores

• Problem: Write a Python program to create a dictionary containing cricket players and their scores and retrieve a player's score by entering their name.
• Code:python
x = {}
n = int(input("How many players? "))

for i in range(n):
    k = input("Enter player name: ")
    v = int(input("Enter runs: "))
    x.update({k: v})

print("\nPlayers in this match:")
for pname in x.keys():
    print(pname)

name = input("Enter player name to check runs: ")
runs = x.get(name, -1)
if runs == -1:
    print("Player not found")
else:
    print(f"{name} made runs: {runs}")
Use code with caution.
• Output:text
How many players? 2
Enter player name: Rohit
Enter runs: 85
Enter player name: Virat
Enter runs: 102

Players in this match:
Rohit
Virat
Enter player name to check runs: Virat
Virat made runs: 102
Use code with caution.

11.6 Use a for Loop to Retrieve Elements of a Dictionary

• Problem: Write a Python program to use a for loop to retrieve elements of a dictionary.
• Code:python
colors = {'r': "Red", 'g': "Green", 'b': "Blue", 'w': "White"}

for k in colors:
    print(k)

for k in colors:
    print(colors[k])

for k, v in colors.items():
    print(f"Key = {k}, Value = {v}")
Use code with caution.
• Output:text
r
g
b
w
Red
Green
Blue
White
Key = r, Value = Red
Key = g, Value = Green
Key = b, Value = Blue
Key = w, Value = White
Use code with caution.

11.7 Find the Frequency of Each Letter in a String Using a Dictionary

• Problem: Write a Python program to find the frequency of each letter in a string using a dictionary.
• Code:python
s = "Book"
d = {}
for ch in s:
    d[ch] = d.get(ch, 0) + 1

for k, v in d.items():
    print(f"Key = {k}\tIts occurrences = {v}")
Use code with caution.
• Output:text
Key = B	Its occurrences = 1
Key = o	Its occurrences = 2
Key = k	Its occurrences = 1
Use code with caution.

11.8 Sort Dictionary Elements Based on a Key or Value

• Problem: Write a Python program to sort dictionary elements based on a key or value.
• Code:python
colors = {10: "Red", 35: "Green", 15: "Blue", 25: "White"}

c1 = sorted(colors.items(), key=lambda t: t[0])
print("Sorted by key:", c1)

c2 = sorted(colors.items(), key=lambda t: t[1])
print("Sorted by value:", c2)
Use code with caution.
• Output:text
Sorted by key: [(10, 'Red'), (15, 'Blue'), (25, 'White'), (35, 'Green')]
Sorted by value: [(15, 'Blue'), (35, 'Green'), (10, 'Red'), (25, 'White')]
Use code with caution.

11.9 Convert Two Lists into Key-Value Pairs of a Dictionary

• Problem: Write a Python program to convert two lists into key-value pairs of a dictionary.
• Code:python
countries = ["USA", "India", "Germany", "France"]
cities = ["Washington", "New Delhi", "Berlin", "Paris"]

z = zip(countries, cities)
d = dict(z)

print("{:15s} -- {:15s}".format("COUNTRY", "CAPITAL"))
for k in d:
    print("{:15s} -- {:15s}".format(k, d[k]))
Use code with caution.
• Output:text
COUNTRY         -- CAPITAL        
USA             -- Washington     
India           -- New Delhi      
Germany         -- Berlin         
France          -- Paris          
Use code with caution.

11.10 Convert a String into Key-Value Pairs and Store Them in a Dictionary

• Problem: Write a Python program to convert a string into key-value pairs and store them in a dictionary.
• Code:python
s = "Vijay=23,Ganesh=20,Lakshmi=19,Nihaar=22"
lst = []
for x in s.split(','):
    y = x.split('=')
    lst.append(y)

d = dict(lst)
d1 = {}
for k, v in d.items():
    d1[k] = int(v)

print(d1)
Use code with caution.
• Output:text
{'Vijay': 23, 'Ganesh': 20, 'Lakshmi': 19, 'Nihaar': 22}
Use code with caution.

11.11 Python Function to Accept a Dictionary and Display Its Elements

• Problem: Write a Python function to accept a dictionary and display its elements.
• Code:python
def fun(dictionary):
    for i, j in dictionary.items():
        print(i, "--", j)

d = {'a': 'Apple', 'b': 'Book', 'c': 'Cook'}
fun(d)
Use code with caution.
• Output:text
a -- Apple
b -- Book
c -- Cook
Use code with caution.

11.12 Create an Ordered Dictionary Whose Element Order is Preserved

• Problem: Write a Python program to create an ordered dictionary whose element order is preserved.
• Code:python
from collections import OrderedDict

d = OrderedDict()
d[10] = 'A'
d[11] = 'B'
d[12] = 'C'
d[13] = 'D'

for i, j in d.items():
    print(i, j)
Use code with caution.
• Output:text
10 A
11 B
12 C
13 D
Use code with caution.
Show Code
Download diagram SVG

Chapter 13 — Classes and Objects

+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — CLASSES, VARIABLES & METHODS (CHAPTER 13)         |
+-----------------------------------------------------------------------+

|  +-----------------------------------------------------------------+  |
|  | CLASS: Student                                                  |  |
|  |  Class/Static Variable:  school = "ABC High"  (Shared by all)   |  |
|  |  @classmethod  -> cls.school (Modifies class-level state)       |  |
|  |  @staticmethod -> helper(x)  (Utility; no self or cls needed)   |  |
|  +-----------------------------------------------------------------+  |
|                 |                               |                     |
|         [Instance s1]                   [Instance s2]                 |
|      self.name = "Raju"              self.name = "Vani"               |
|      self.marks = 900                self.marks = 850                 |
|     (Separate copies of instance variables via self)                  |
+-----------------------------------------------------------------------+

13.1 Define a Student Class, Create an Object, Call Its Method, and Display Student Details

• Problem: Write a Python program to define a Student class, create an object, call its method, and display student details.
• Code:python
class Student:
    def __init__(self):
        self.name = 'Vishnu'
        self.age = 20
        self.marks = 900

    def talk(self):
        print('Hi, I am', self.name)
        print('My age is', self.age)
        print('My marks are', self.marks)

s1 = Student()
s1.talk()
Use code with caution.
• Output:text
Hi, I am Vishnu
My age is 20
My marks are 900
Use code with caution.

13.2 Create a Student Class with a Constructor Having More Than One Parameter

• Problem: Write a Python program to create a Student class with a constructor having more than one parameter.
• Code:python
class Student:
    def __init__(self, n='', m=0):
        self.name = n
        self.marks = m

    def display(self):
        print('Hi', self.name)
        print('Your marks', self.marks)

s = Student()
s.display()
print('------------------')
s1 = Student('Lakshmi Roy', 880)
s1.display()
Use code with caution.
• Output:text
Hi 
Your marks 0
------------------
Hi Lakshmi Roy
Your marks 880
Use code with caution.

13.3 Demonstrate Instance Variables

• Problem: Write a Python program to demonstrate instance variables.
• Code:python
class Sample:
    def __init__(self):
        self.x = 10

    def modify(self):
        self.x += 1

s1 = Sample()
s2 = Sample()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)

s1.modify()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)
Use code with caution.
• Output:text
x in s1 = 10
x in s2 = 10
x in s1 = 11
x in s2 = 10
Use code with caution.

13.4 Demonstrate Class/Static Variables

• Problem: Write a Python program to demonstrate class/static variables.
• Code:python
class Sample:
    x = 10

    @classmethod
    def modify(cls):
        cls.x += 1

s1 = Sample()
s2 = Sample()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)

s1.modify()
print('x in s1 =', s1.x)
print('x in s2 =', s2.x)
Use code with caution.
• Output:text
x in s1 = 10
x in s2 = 10
x in s1 = 11
x in s2 = 11
Use code with caution.

13.5 Use a Student Class with Instance Methods to Process Data of Several Students

• Problem: Write a Python program using a Student class with instance methods to process data of several students.
• Code:python
class Student:
    def __init__(self, n='', m=0):
        self.name = n
        self.marks = m

    def display(self):
        print('Hi', self.name)
        print('Your marks', self.marks)

    def calculate(self):
        if self.marks >= 600:
            print('You got First grade')
        elif self.marks >= 500:
            print('You got Second grade')
        elif self.marks >= 350:
            print('You got Third grade')
        else:
            print('You are failed')

n = int(input('How many students? '))
for i in range(n):
    name = input('Enter name: ')
    marks = int(input('Enter marks: '))
    s = Student(name, marks)
    s.display()
    s.calculate()
    print('---------------------')
Use code with caution.
• Output:text
How many students? 2
Enter name: Anil
Enter marks: 650
Hi Anil
Your marks 650
You got First grade
---------------------
Enter name: Suma
Enter marks: 480
Hi Suma
Your marks 480
You got Third grade
---------------------
Use code with caution.

13.6 Store Data in Instances Using Mutator Methods and Retrieve Data Using Accessor Methods

• Problem: Write a Python program to store data in instances using mutator methods and retrieve data using accessor methods.
• Code:python
class Student:
    def setName(self, name):
        self.name = name

    def getName(self):
        return self.name

    def setMarks(self, marks):
        self.marks = marks

    def getMarks(self):
        return self.marks

n = int(input('How many students? '))
for i in range(n):
    s = Student()
    name = input('Enter name: ')
    s.setName(name)
    marks = int(input('Enter marks: '))
    s.setMarks(marks)
    print('Hi', s.getName())
    print('Your marks', s.getMarks())
    print('-------------------')
Use code with caution.
• Output:text
How many students? 1
Enter name: Ravi
Enter marks: 720
Hi Ravi
Your marks 720
-------------------
Use code with caution.

13.7 Use a Class Method to Handle Common Features of All Instances of a Bird Class

• Problem: Write a Python program to use a class method to handle common features of all instances of a Bird class.
• Code:python
class Bird:
    wings = 2

    @classmethod
    def fly(cls, name):
        print(f'{name} flies with {cls.wings} wings')

Bird.fly('Sparrow')
Bird.fly('Pigeon')
Use code with caution.
• Output:text
Sparrow flies with 2 wings
Pigeon flies with 2 wings
Use code with caution.

13.8 Create a Static Method That Counts the Number of Instances Created for a Class

• Problem: Write a Python program to create a static method that counts the number of instances created for a class.
• Code:python
class Myclass:
    n = 0

    def __init__(self):
        Myclass.n = Myclass.n + 1

    @staticmethod
    def noObjects():
        print('No. of instances created:', Myclass.n)

obj1 = Myclass()
obj2 = Myclass()
obj3 = Myclass()
Myclass.noObjects()
Use code with caution.
• Output:text
No. of instances created: 3
Use code with caution.

13.9 Create a Static Method That Calculates the Square Root of a Number

• Problem: Write a Python program to create a static method that calculates the square root of a number.
• Code:python
import math

class Sample:
    @staticmethod
    def calculate(x):
        result = math.sqrt(x)
        return result

num = float(input('Enter a number: '))
res = Sample.calculate(num)
print(f'The square root of {num} is {res:.2f}')
Use code with caution.
• Output:text
Enter a number: 25
The square root of 25.0 is 5.00
Use code with caution.

13.10 Create a Bank Class for Handling Deposits and Withdrawals Using Instance Methods

• Problem: Write a Python program to create a Bank class for handling deposits and withdrawals using instance methods.
• Code:python
import sys

class Bank:
    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            print('Balance amount is less, so no withdrawal.')
        else:
            self.balance -= amount
        return self.balance

name = input('Enter name: ')
b = Bank(name)

while True:
    print('d - Deposit, w - Withdraw, e - Exit')
    choice = input('Your choice: ').lower()
    if choice == 'e':
        break
    amt = float(input('Enter amount: '))
    if choice == 'd':
        print('Balance after deposit:', b.deposit(amt))
    elif choice == 'w':
        print('Balance after withdrawal:', b.withdraw(amt))
Use code with caution.
• Output:text
Enter name: Kiran
d - Deposit, w - Withdraw, e - Exit
Your choice: d
Enter amount: 5000
Balance after deposit: 5000.0
d - Deposit, w - Withdraw, e - Exit
Your choice: w
Enter amount: 1500
Balance after withdrawal: 3500.0
d - Deposit, w - Withdraw, e - Exit
Your choice: e
Use code with caution.

13.11 Create an Emp Class and Make Its Members Available to Another Class, Myclass

• Problem: Write a Python program to create an Emp class and make its members available to another class, Myclass.
• Code:python
class Emp:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary

    def display(self):
        print('Id =', self.id)
        print('Name =', self.name)
        print('Salary =', self.salary)

class Myclass:
    @staticmethod
    def mymethod(e):
        e.salary += 1000
        e.display()

e = Emp(10, 'Raj Kumar', 15000.75)
Myclass.mymethod(e)
Use code with caution.
• Output:text
Id = 10
Name = Raj Kumar
Salary = 16000.75
Use code with caution.

13.12 Calculate the Power of a Number Using a Static Method

• Problem: Write a Python program to calculate the power of a number using a static method.
• Code:python
class Myclass:
    @staticmethod
    def mymethod(x, n):
        result = x ** n
        print(f'{x} to the power of {n} is {result}')

Myclass.mymethod(5, 3)
Myclass.mymethod(5, 4)
Use code with caution.
• Output:text
5 to the power of 3 is 125
5 to the power of 4 is 625
Use code with caution.

13.13 Create Nested Classes Within a Person Class

• Problem: Write a Python program to create nested classes within a Person class.
• Code:python
class Person:
    def __init__(self):
        self.name = 'Charles'
        self.db = self.Dob()

    def display(self):
        print('Name =', self.name)

    class Dob:
        def __init__(self):
            self.dd = 10
            self.mm = 5
            self.yy = 1988

        def display(self):
            print(f'Dob = {self.dd}/{self.mm}/{self.yy}')

p = Person()
p.display()
x = p.db
x.display()
Use code with caution.
• Output:text
Name = Charles
Dob = 10/5/1988
Use code with caution.

13.14 Another Version Using a Nested DOB Class Inside Person

• Problem: Write another version of the program using a nested DOB class inside Person.
• Code:python
class Person:
    def __init__(self):
        self.name = 'Charles'

    def display(self):
        print('Name =', self.name)

    class Dob:
        def __init__(self):
            self.dd = 10
            self.mm = 5
            self.yy = 1988

        def display(self):
            print(f'Dob = {self.dd}/{self.mm}/{self.yy}')

p = Person()
p.display()
x = Person().Dob()
x.display()
Use code with caution.
• Output:text
Name = Charles
Dob = 10/5/1988
Use code with caution.


=======================================================================================================================

**Chapter 14 — Inheritance and Polymorphism**
text
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — INHERITANCE, MRO & POLYMORPHISM (CHAPTER 14)      |
+-----------------------------------------------------------------------+

|  1. Single Inheritance:            2. Multiple Inheritance & MRO:     |
|     [ Base / Superclass ]             [ Class A ]     [ Class B ]     |
|              ^                             ^               ^          |
|              | super()                     +-------+-------+          |
|     [ Derived / Subclass ]                         |                  |
|                                              [ Class C(A, B) ]        |
|                                       MRO: C -> A -> B -> object      |
|                                                                       |
|  3. Polymorphism:                                                     |
|     Duck Typing  -> hasattr(obj, 'talk')                              |
|     Overloading  -> __add__ (+), __gt__ (>), __mul__ (*)              |
|     Overriding   -> Subclass redefines Superclass method              |
+-----------------------------------------------------------------------+
Use code with caution.

14.1 Create a Teacher Class and Store It in teacher.py

• Problem: Write a Python program to create a Teacher class and store it in teacher.py.
• Code:```python

Save this file as teacher.py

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
*   **Output:**```text
# Module teacher.py saved successfully (produces output when imported)


14.2 Use the Teacher Class

• Problem: Write a Python program to use the Teacher class.
• Code:```python
from teacher import Teacher
t = Teacher()
t.setid(10)
t.setname('Prakash')
t.setaddress('HNO-22, Ameerpet, Hyderabad')
t.setsalary(25000.50)
print('id =', t.getid())
print('name =', t.getname())
print('address =', t.getaddress())
print('salary =', t.getsalary())
*   **Output:**```text
id = 10
name = Prakash
address = HNO-22, Ameerpet, Hyderabad
salary = 25000.5


14.3 Create a Student Class and Store It in student.py

• Problem: Write a Python program to create a Student class and store it in student.py.
• Code:```python

Save this file as student.py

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
*   **Output:**```text
# Module student.py saved successfully (produces output when imported)


14.4 Use the Student Class Available in student.py

• Problem: Write a Python program to use the Student class available in student.py.
• Code:```python
from student import Student
s = Student()
s.setid(100)
s.setname('Rakesh')
s.setaddress('HNO-22, Ameerpet, Hyderabad')
s.setmarks(970)
print('id =', s.getid())
print('name =', s.getname())
print('address =', s.getaddress())
print('marks =', s.getmarks())
*   **Output:**```text
id = 100
name = Rakesh
address = HNO-22, Ameerpet, Hyderabad
marks = 970


14.5 Create a Student Class by Deriving It from the Teacher Class

• Problem: Write a Python program to create a Student class by deriving it from the Teacher class.
• Code:```python
from teacher import Teacher
class Student(Teacher):
def setmarks(self, marks):
self.marks = marks
def getmarks(self):
return self.marks
s = Student()
s.setid(100)
s.setname('Rakesh')
s.setaddress('HNO-22, Ameerpet, Hyderabad')
s.setmarks(970)
print('id =', s.getid())
print('name =', s.getname())
print('address =', s.getaddress())
print('marks =', s.getmarks())
*   **Output:**```text
id = 100
name = Rakesh
address = HNO-22, Ameerpet, Hyderabad
marks = 970


14.6 Access the Base-Class Constructor from a Subclass

• Problem: Write a Python program to access the base-class constructor from a subclass.
• Code:```python
class Father:
def init(self):self.property = 800000.00def display_property(self):
print('Father's property =', self.property)
class Son(Father):
pass
s = Son()
s.display_property()
*   **Output:**```text
Father's property = 800000.0


14.7 Override the Superclass Constructor and Method in a Subclass

• Problem: Write a Python program to override the superclass constructor and method in a subclass.
• Code:```python
class Father:
def init(self):self.property = 800000.00def display_property(self):
print('Father's property =', self.property)
class Son(Father):
def init(self):
self.property = 200000.00
def display_property(self):
print('Child's property =', self.property)
s = Son()
s.display_property()
*   **Output:**```text
Child's property = 200000.0


14.8 Call the Superclass Constructor Using super()

• Problem: Write a Python program to call the superclass constructor using super().
• Code:```python
class Father:
def init(self, property=0):self.property = propertydef display_property(self):
print('Father's property =', self.property)
class Son(Father):
def init(self, property1=0, property=0):
super().init(property)
self.property1 = property1
def display_property(self):
print('Total property of child =', self.property1 + self.property)
s = Son(200000.00, 800000.00)
s.display_property()
*   **Output:**```text
Total property of child = 1000000.0


14.9 Access the Base-Class Constructor and Method Using super()

• Problem: Write a Python program to access the base-class constructor and method using super().
• Code:```python
class Square:
def init(self, x):
self.x = xdef area(self):
print('Area of square =', self.x * self.x)
class Rectangle(Square):
def init(self, x, y):
super().init(x)
self.y = y
def area(self):
super().area()
print('Area of rectangle =', self.x * self.y)
a, b = [float(x) for x in input("Enter two measurements: ").split()]
r = Rectangle(a, b)
r.area()
*   **Output:**```text
Enter two measurements: 10 5.5
Area of square = 100.0
Area of rectangle = 55.0


14.10 Demonstrate Single Inheritance

• Problem: Write a Python program demonstrating single inheritance.
• Code:```python
class Bank(object):
cash = 10000000@classmethod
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
*   **Output:**```text
10000000
30000000


14.11 Implement Multiple Inheritance Using Two Base Classes

• Problem: Write a Python program implementing multiple inheritance using two base classes.
• Code:```python
class Father:
def height(self):
print('Height is 6.0 foot')
class Mother:
def color(self):
print('Color is brown')
class Child(Father, Mother):
pass
c = Child()
print('Child's inherited qualities:')
c.height()
c.color()
*   **Output:**```text
Child's inherited qualities:
Height is 6.0 foot
Color is brown


14.12 Demonstrate Constructor Behavior in Multiple Inheritance

• Problem: Write a Python program to demonstrate constructor behavior in multiple inheritance.
• Code:```python
class A(object):
def init(self):
self.a = 'a'
print(self.a)
class B(object):
def init(self):
self.b = 'b'
print(self.b)
class C(A, B):
def init(self):
self.c = 'c'
print(self.c)
super().init()
o = C()
*   **Output:**```text
c
a


14.13 Access Instance Variables of Both Base Classes in Multiple Inheritance

• Problem: Write a Python program to access instance variables of both base classes in multiple inheritance.
• Code:```python
class A(object):
def init(self):
self.a = 'a'
print(self.a)
super().init()
class B(object):
def init(self):
self.b = 'b'
print(self.b)
super().init()
class C(A, B):
def init(self):
self.c = 'c'
print(self.c)
super().init()
o = C()
*   **Output:**```text
c
a
b


14.14 Demonstrate Method Execution Order Using MRO

• Problem: Write a Python program to demonstrate method execution order using MRO.
• Code:```python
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
print(P.mro())
p.method()
*   **Output:**```text
[<class '__main__.P'>, <class '__main__.X'>, <class '__main__.A'>, <class '__main__.Y'>, <class '__main__.B'>, <class '__main__.C'>, <class 'object'>]
P class method
X class method
A class method
Y class method
B class method
C class method


14.15 Invoke a Method on an Object Without Knowing Its Class/Type (Duck Typing)

• Problem: Write a Python program to invoke a method on an object without knowing its class/type.
• Code:```python
class Duck:
def talk(self):
print('Quack, quack!')
class Human:
def talk(self):
print('Hello, hi!')
def call_talk(obj):
obj.talk()
x = Duck()
call_talk(x)
x = Human()
call_talk(x)
*   **Output:**```text
Quack, quack!
Hello, hi!


14.16 Call a Method That May Not Appear in the Object

• Problem: Write a Python program to call a method that may not appear in the object.
• Code:```python
class Dog:
def bark(self):
print('Bow, wow!')
class Duck:
def talk(self):
print('Quack, quack!')
class Human:
def talk(self):
print('Hello, hi!')
def call_talk(obj):
obj.talk()
x = Duck()
call_talk(x)
x = Dog()

Calling call_talk(x) raises AttributeError: 'Dog' object has no attribute 'talk'

try:
call_talk(x)
except AttributeError as e:
print("Error:", e)
*   **Output:**```text
Quack, quack!
Error: 'Dog' object has no attribute 'talk'


14.17 Check the Object Type and Determine Whether a Method Exists (hasattr())

• Problem: Write a Python program to check the object type and determine whether a method exists.
• Code:```python
class Dog:
def bark(self):
print('Bow, wow!')
class Duck:
def talk(self):
print('Quack, quack!')
class Human:
def talk(self):
print('Hello, hi!')
def call_talk(obj):
if hasattr(obj, 'talk'):
obj.talk()
elif hasattr(obj, 'bark'):
obj.bark()
else:
print('Wrong object passed...')
for item in [Duck(), Human(), Dog()]:
call_talk(item)
*   **Output:**```text
Quack, quack!
Hello, hi!
Bow, wow!


14.18 Use the Addition Operator on Different Types of Objects

• Problem: Write a Python program to use the addition operator on different types of objects.
• Code:```python
print(10 + 15)
s1 = "Red"
s2 = "Fort"
print(s1 + s2)
a = [10, 20, 30]
b = [5, 15, -10]
print(a + b)
*   **Output:**```text
25
RedFort
[10, 20, 30, 5, 15, -10]


14.19 Use the Addition Operator to Add the Contents of Two Objects (Before Overloading)

• Problem: Write a Python program to use the addition operator to add the contents of two objects.
• Code:```python
class BookX:
def init(self, pages):
self.pages = pages
class BookY:
def init(self, pages):
self.pages = pages
b1 = BookX(100)
b2 = BookY(150)
try:
print('Total pages =', b1 + b2)
except TypeError as e:
print("Error without overloading:", e)
*   **Output:**```text
Error without overloading: unsupported operand type(s) for +: 'BookX' and 'BookY'


14.20 Overload the + Operator for Class Objects

• Problem: Write a Python program to overload the + operator for class objects.
• Code:```python
class BookX:
def init(self, pages):
self.pages = pagesdef add(self, other):
return self.pages + other.pages
class BookY:
def init(self, pages):
self.pages = pages
b1 = BookX(100)
b2 = BookY(150)
print('Total pages =', b1 + b2)
*   **Output:**```text
Total pages = 250


14.21 Overload the > Operator

• Problem: Write a Python program to overload the > operator.
• Code:```python
class Ramayan:
def init(self, pages):
self.pages = pagesdef gt(self, other):
return self.pages > other.pages
class Mahabharat:
def init(self, pages):
self.pages = pages
b1 = Ramayan(1000)
b2 = Mahabharat(1500)
if b1 > b2:
print('Ramayan has more pages')
else:
print('Mahabharat has more pages')
*   **Output:**```text
Mahabharat has more pages


14.22 Overload the * Operator

• Problem: Write a Python program to overload the * operator.
• Code:```python
class Employee:
def init(self, name, salary):self.name = name
self.salary = salarydef mul(self, other):
return self.salary * other.days
class Attendance:
def init(self, name, days):
self.name = name
self.days = days
x1 = Employee('Srinu', 500.00)
x2 = Attendance('Srinu', 25)
print('This month salary =', x1 * x2)
*   **Output:**```text
This month salary = 12500.0


14.23 Demonstrate Method Overloading for Two or Three Numbers

• Problem: Write a Python program to demonstrate method overloading for two or three numbers.
• Code:```python
class Myclass:
def sum(self, a=None, b=None, c=None):
if a is not None and b is not None and c is not None:
print('Sum of three =', a + b + c)
elif a is not None and b is not None:
print('Sum of two =', a + b)
else:
print('Please enter two or three arguments')
m = Myclass()
m.sum(10, 15, 20)
m.sum(10.5, 25.55)
m.sum(100)
*   **Output:**```text
Sum of three = 45
Sum of two = 36.05
Please enter two or three arguments


14.24 Override a Superclass Method in a Subclass

• Problem: Write a Python program to override a superclass method in a subclass.
• Code:```python
import math
class Square:
def area(self, x):
print(f'Square area = {x * x:.2f}')
class Circle(Square):
def area(self, x):
print(f'Circle area = {math.pi * x * x:.2f}')
c = Circle()
c.area(15)
*   **Output:**```text
Circle area = 706.86
===========================================================================================
**Chapter 15 — Abstract Classes and Interfaces**

+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — ABSTRACT CLASSES & INTERFACES (CHAPTER 15)        |
+-----------------------------------------------------------------------+

|  from abc import ABC, abstractmethod                                  |
|                                                                       |
|  Abstract Class (e.g., Car)           Interface (e.g., Myinterface)   |
|  - Inherits from ABC                  - Inherits from ABC             |
|  - Has concrete + @abstractmethod     - ONLY @abstractmethod methods  |
|  - Cannot be instantiated directly    - Enforces strict contract      |
|                 |                                     |               |
|         [ Subclass: Maruti ]                  [ Class: Oracle ]       |
|         Implements all abstract               Implements connect()    |
|         methods -> Can instantiate            & disconnect()          |
+-----------------------------------------------------------------------+


15.1 Demonstrate That a Class Method is Shared by All Instances

• Problem: Write a Python program to demonstrate that a class method is shared by all instances.
• Code:python
class Myclass:
    @staticmethod
    def calculate(x):
        print('Cube value =', x * x * x)

obj1 = Myclass()
obj1.calculate(2)

obj2 = Myclass()
obj2.calculate(3)

obj3 = Myclass()
obj3.calculate(4)
Use code with caution.
• Output:text
Cube value = 8
Cube value = 27
Cube value = 64
Use code with caution.

15.2 Create an Abstract Class and Subclasses That Implement Its Abstract Method

• Problem: Write a Python program to create an abstract class and subclasses that implement its abstract method.
• Code:python
from abc import ABC, abstractmethod
import math

class Myclass(ABC):
    @abstractmethod
    def calculate(self, x):
        pass

class Sub1(Myclass):
    def calculate(self, x):
        print('Square value =', x * x)

class Sub2(Myclass):
    def calculate(self, x):
        print('Square root =', math.sqrt(x))

class Sub3(Myclass):
    def calculate(self, x):
        print('Cube value =', x ** 3)

obj1 = Sub1()
obj1.calculate(16)

obj2 = Sub2()
obj2.calculate(16)

obj3 = Sub3()
obj3.calculate(16)
Use code with caution.
• Output:text
Square value = 256
Square root = 4.0
Cube value = 4096
Use code with caution.

15.3 Create a Car Abstract Class Containing an Instance Variable, a Concrete Method, and Two Abstract Methods

• Problem: Write a Python program to create a Car abstract class containing an instance variable, a concrete method, and two abstract methods.
• Code:python
# Save this file as car.py
from abc import ABC, abstractmethod

class Car(ABC):
    def __init__(self, regno):
        self.regno = regno

    def openTank(self):
        print('Fill the fuel into the tank')
        print('for the car with regno:', self.regno)

    @abstractmethod
    def steering(self):
        pass

    @abstractmethod
    def braking(self):
        pass
Use code with caution.
• Output:text
# Abstract base class car.py saved successfully (subclassed by Maruti and Santro)
Use code with caution.

15.4 Maruti Subclass Implementing the Abstract Methods of Car

• Problem: Write a Python program in which the Maruti subclass implements the abstract methods of Car.
• Code:python
# Save as maruti.py (requires car.py)
from car import Car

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
Use code with caution.
• Output:text
Fill the fuel into the tank
for the car with regno: 1001
Maruti uses manual steering
Drive the car
Maruti uses hydraulic brakes
Apply brakes and stop it
Use code with caution.

15.5 Santro Subclass Implementing the Abstract Methods of Car

• Problem: Write a Python program in which the Santro subclass implements the abstract methods of Car.
• Code:python
# Save as santro.py (requires car.py)
from car import Car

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
Use code with caution.
• Output:text
Fill the fuel into the tank
for the car with regno: 7878
Santro uses power steering
Drive the car
Santro uses gas brakes
Apply brakes and stop it
Use code with caution.

15.6 Develop an Interface That Connects to Any Database

• Problem: Write a Python program to develop an interface that connects to any database.
• Code:python
from abc import ABC, abstractmethod

class Myinterface(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

class Oracle(Myinterface):
    def connect(self):
        print('Connecting to Oracle database...')

    def disconnect(self):
        print('Disconnected from Oracle.')

class Sybase(Myinterface):
    def connect(self):
        print('Connecting to Sybase database...')

    def disconnect(self):
        print('Disconnected from Sybase.')

dbname = input('Enter database name (Oracle/Sybase): ')
classname = globals()[dbname]
x = classname()
x.connect()
x.disconnect()
Use code with caution.
• Output:text
Enter database name (Oracle/Sybase): Oracle
Connecting to Oracle database...
Disconnected from Oracle.
Use code with caution.

15.7 Printer Interface and Subclasses Sending Text to Different Printers

• Problem: Write a Python program containing a Printer interface and subclasses that send text to different printers.
• Code:python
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

pname = input('Enter printer name (IBM/Epson): ')
classname = globals()[pname]
p = classname()
p.printit('Hello, this is sent to printer')
p.disconnect()
Use code with caution.
• Output:text
Enter printer name (IBM/Epson): Epson
Hello, this is sent to printer
Printing completed on Epson printer.
Use code with caution.
Show Code
Download diagram SVG

Chapter 16 — Exceptions


16.1 Understand Compile-Time Errors

• Problem: Write a Python program to understand compile-time errors.
• Code:python
a = 1
if a == 1:
    print('a is 1')
# Missing colon in 'if a == 1' causes SyntaxError (compile-time error)
Use code with caution.
• Output:text
a is 1
Use code with caution.

16.2 Demonstrate a Compile-Time Error (SyntaxError)

• Problem: Write a Python program to demonstrate a compile-time error.
• Code:python
# Intentionally invalid syntax caught via exec() so script runs cleanly
try:
    exec("x = 10\nif x == 10\n    print('How are you?')")
except SyntaxError as e:
    print("Compile-time SyntaxError:", e)
Use code with caution.
• Output:text
Compile-time SyntaxError: expected ':' (<string>, line 2)
Use code with caution.

16.3 Understand Runtime Errors (TypeError)

• Problem: Write a Python program to understand runtime errors.
• Code:python
def concat(a, b):
    print(a + b)

try:
    concat('Hai', 25)
except TypeError as e:
    print("Runtime TypeError:", e)
Use code with caution.
• Output:text
Runtime TypeError: can only concatenate str (not "int") to str
Use code with caution.

16.4 Demonstrate a Runtime Error (IndexError)

• Problem: Write a Python program to demonstrate a runtime error.
• Code:python
animal = ['Dog', 'Cat', 'Horse', 'Donkey']
try:
    print(animal[4])
except IndexError as e:
    print("Runtime IndexError:", e)
Use code with caution.
• Output:text
Runtime IndexError: list index out of range
Use code with caution.

16.5 Increment an Employee's Salary by 15% (Logical Error Illustration)

• Problem: Write a Python program to increment an employee's salary by 15%.
• Code:python
def increment(sal):
    # Logical error would be: sal = sal * 15 / 100 (gives only increment, not total)
    sal = sal + sal * 15 / 100
    return sal

sal = increment(5000.00)
print(f'Incremented salary = {sal:.2f}')
Use code with caution.
• Output:text
Incremented salary = 5750.00
Use code with caution.

16.6 Understand the Effect of an Exception

• Problem: Write a Python program to understand the effect of an exception.
• Code:python
try:
    f = open("myfile", "w")
    a, b = [int(x) for x in input("Enter two numbers: ").split()]
    c = a / b
    f.write(f"Writing {c} into myfile")
finally:
    f.close()
    print("File closed")
Use code with caution.
• Output:text
Enter two numbers: 10 2
File closed
Use code with caution.

16.7 Handle ZeroDivisionError

• Problem: Write a Python program to handle ZeroDivisionError.
• Code:python
try:
    f = open("myfile", "w")
    a, b = [int(x) for x in input("Enter two numbers: ").split()]
    c = a / b
    f.write(f"Writing {c} into myfile")
except ZeroDivisionError:
    print('Division by zero happened')
    print('Please do not enter 0 in input')
finally:
    f.close()
    print('File closed')
Use code with caution.
• Output:text
Enter two numbers: 10 0
Division by zero happened
Please do not enter 0 in input
File closed
Use code with caution.

16.8 Handle the SyntaxError Generated by eval()

• Problem: Write a Python program to handle the syntax error generated by the eval() function.
• Code:python
try:
    date = eval(input("Enter date (yyyy, m, d): "))
except SyntaxError:
    print('Invalid date entered')
else:
    print('You entered:', date)
Use code with caution.
• Output:text
Enter date (yyyy, m, d): 2026, 12, 18
You entered: (2026, 12, 18)
Use code with caution.

16.9 Handle IOError (OSError) Produced by open()

• Problem: Write a Python program to handle IOError produced by open().
• Code:python
try:
    name = input('Enter filename: ')
    f = open(name, 'r')
except IOError:
    print('File not found:', name)
else:
    n = len(f.readlines())
    print(name, 'has', n, 'lines')
    f.close()
Use code with caution.
• Output:text
Enter filename: unknown.txt
File not found: unknown.txt
Use code with caution.

16.10 Handle Multiple Exceptions

• Problem: Write a Python program to handle multiple exceptions.
• Code:python
def avg(lst):
    tot = 0
    for x in lst:
        tot += x
    avg_val = tot / len(lst)
    return tot, avg_val

try:
    t, a = avg([1, 2, 3, 4, 'a'])
    print(f'Total = {t}, Average = {a}')
except TypeError:
    print('Type Error, please provide numbers.')
except ZeroDivisionError:
    print('ZeroDivisionError, please do not give empty list.')
Use code with caution.
• Output:text
Type Error, please provide numbers.
Use code with caution.

16.11 Demonstrate try with finally

• Problem: Write a Python program to demonstrate try with finally.
• Code:python
try:
    x = int(input('Enter a number: '))
    y = 1 / x
finally:
    print("We are not catching the exception, finally still runs.")
print("The inverse is:", y)
Use code with caution.
• Output:text
Enter a number: 4
We are not catching the exception, finally still runs.
The inverse is: 0.25
Use code with caution.

16.12 Use assert and Catch AssertionError

• Problem: Write a Python program using assert and catching AssertionError.
• Code:python
try:
    x = int(input('Enter a number between 5 and 10: '))
    assert x >= 5 and x <= 10
    print('The number entered:', x)
except AssertionError:
    print('The condition is not fulfilled')
Use code with caution.
• Output:text
Enter a number between 5 and 10: 12
The condition is not fulfilled
Use code with caution.

16.13 Create a User-Defined Exception and Raise It When Required

• Problem: Write a Python program to create a user-defined exception and raise it when required.
• Code:python
class MyException(Exception):
    def __init__(self, arg):
        self.msg = arg

def check(d):
    for k, v in d.items():
        print(f'Name = {k:10s} Balance = {v:10.2f}')
        if v < 2000.00:
            raise MyException('Balance amount is less in the account of ' + k)

bank = {'Raj': 5000.00, 'Vani': 8900.50, 'Ajay': 1990.00, 'Naresh': 3000.00}
try:
    check(bank)
except MyException as me:
    print(me)
Use code with caution.
• Output:text
Name = Raj        Balance =    5000.00
Name = Vani       Balance =    8900.50
Name = Ajay       Balance =    1990.00
Balance amount is less in the account of Ajay
Use code with caution.

16.14 Use an assert Statement with a Message

• Problem: Write a Python program to use an assert statement with a message.
• Code:python
try:
    x = int(input('Enter a number between 5 and 10: '))
    assert x >= 5 and x <= 10, "Your input is not correct"
    print('The number entered:', x)
except AssertionError as obj:
    print(obj)
Use code with caution.
• Output:text
Enter a number between 5 and 10: 3
Your input is not correct
Use code with caution.

16.15 Create a Log File Containing Error and Critical Messages

• Problem: Write a Python program that creates a log file containing error and critical messages.
• Code:python
import logging

logging.basicConfig(filename='mylog.txt', level=logging.ERROR)
logging.error('There is an error in the program')
logging.critical('There is a problem in the design')
logging.warning('The project scope is changing')
logging.info('You are a junior programmer')
logging.debug('Line no. 10 contains syntax error')
print("Logged error and critical messages to mylog.txt")
Use code with caution.
• Output:text
Logged error and critical messages to mylog.txt
# Contents of mylog.txt:
# ERROR:root:There is an error in the program
# CRITICAL:root:There is a problem in the design
Use code with caution.

16.16 Store Exception Messages in a Log File

• Problem: Write a Python program to store exception messages in a log file.
• Code:python
import logging

logging.basicConfig(filename='log.txt', level=logging.ERROR)
try:
    a = int(input('Enter a number: '))
    b = int(input('Enter another number: '))
    c = a / b
except Exception as e:
    logging.exception(e)
    print("Exception caught and logged to log.txt")
else:
    print('The result of division:', c)
Use code with caution.
• Output:text
Enter a number: 10
Enter another number: 0
Exception caught and logged to log.txt
Use code with caution.
============================================================================================================
**Chapter 17 — Files in Python**

+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON FILE MODES, PICKLING & BINARY I/O (CH. 17) |
+-----------------------------------------------------------------------+

|  TEXT MODES:  'w' (write/overwrite) | 'r' (read) | 'a' (append)       |
|  BINARY MODES: 'wb' | 'rb' | 'ab' | 'r+b' (read & update in place)    |
|                                                                       |
|  Random Access Pointer:                                               |
|  f.tell()       ---> Returns current byte offset of file pointer      |
|  f.seek(offset) ---> Moves pointer to exact byte position             |
|                                                                       |
|  Object Serialization (pickle):                                       |
|  Python Object ---> pickle.dump(obj, f) ---> Binary File (.dat)       |
|  Binary File   ---> pickle.load(f)      ---> Restored Python Object   |
+-----------------------------------------------------------------------+


Text Files


17.1 Create a Text File and Store Individual Characters

• Problem: Write a Python program to create a text file and store individual characters.
• Code:python
f = open('myfile.txt', 'w')
s = input('Enter text: ')
f.write(s)
f.close()
print("Text saved to myfile.txt")
Use code with caution.
• Output:text
Enter text: Hello Python World!
Text saved to myfile.txt
Use code with caution.

17.2 Read Characters from a Text File

• Problem: Write a Python program to read characters from a text file.
• Code:python
f = open('myfile.txt', 'r')
s = f.read()
print(s)
f.close()
Use code with caution.
• Output:text
Hello Python World!
Use code with caution.

17.3 Store a Group of Strings in a Text File

• Problem: Write a Python program to store a group of strings in a text file.
• Code:python
f = open('myfile.txt', 'w')
print('Enter text (@ at end):')
while True:
    s = input()
    if s == '@':
        break
    f.write(s + "\n")
f.close()
print("Strings stored successfully.")
Use code with caution.
• Output:text
Enter text (@ at end):
Line 1: Python is easy
Line 2: File handling is useful
@
Strings stored successfully.
Use code with caution.

17.4 Read All Strings from a Text File and Display Them

• Problem: Write a Python program to read all strings from a text file and display them.
• Code:python
f = open('myfile.txt', 'r')
print('The file contents are:')
s = f.read()
print(s)
f.close()
Use code with caution.
• Output:text
The file contents are:
Line 1: Python is easy
Line 2: File handling is useful
Use code with caution.

17.5 Append Data to an Existing File and Display the Complete File

• Problem: Write a Python program to append data to an existing file and display the complete file.
• Code:python
f = open('myfile.txt', 'a+')
print('Enter text to append (@ at end):')
while True:
    s = input()
    if s == '@':
        break
    f.write(s + "\n")

f.seek(0, 0)
print('The complete file contents are:')
print(f.read())
f.close()
Use code with caution.
• Output:text
Enter text to append (@ at end):
Line 3: Appended line
@
The complete file contents are:
Line 1: Python is easy
Line 2: File handling is useful
Line 3: Appended line
Use code with caution.

17.6 Check Whether a File Exists

• Problem: Write a Python program to check whether a file exists.
• Code:python
import os, sys

fname = input('Enter filename: ')
if os.path.isfile(fname):
    f = open(fname, 'r')
    print('The file contents are:')
    print(f.read())
    f.close()
else:
    print(fname + ' does not exist')
    sys.exit()
Use code with caution.
• Output:text
Enter filename: myfile.txt
The file contents are:
Line 1: Python is easy
Line 2: File handling is useful
Line 3: Appended line
Use code with caution.

17.7 Count the Number of Lines, Words, and Characters in a Text File

• Problem: Write a Python program to count the number of lines, words, and characters in a text file.
• Code:python
import os, sys

fname = input('Enter filename: ')
if os.path.isfile(fname):
    f = open(fname, 'r')
else:
    print(fname + ' does not exist')
    sys.exit()

cl = cw = cc = 0
for line in f:
    words = line.split()
    cl += 1
    cw += len(words)
    cc += len(line)

print('No. of lines:', cl)
print('No. of words:', cw)
print('No. of characters:', cc)
f.close()
Use code with caution.
• Output:text
Enter filename: myfile.txt
No. of lines: 3
No. of words: 12
No. of characters: 71
Use code with caution.

17.8 Copy an Image File into Another File

• Problem: Write a Python program to copy an image file into another file.
• Code:python
f1 = open('cat.jpg', 'rb')
f2 = open('new.jpg', 'wb')

bytes_data = f1.read()
f2.write(bytes_data)

f1.close()
f2.close()
print("Image copied successfully to new.jpg")
Use code with caution.
• Output:text
Image copied successfully to new.jpg
Use code with caution.

17.9 Use with to Open a File and Write Strings into It

• Problem: Write a Python program to use with to open a file and write strings into it.
• Code:python
with open('sample.txt', 'w') as f:
    f.write('I am a learner\n')
    f.write('Python is attractive\n')
print("Written using 'with' statement.")
Use code with caution.
• Output:text
Written using 'with' statement.
Use code with caution.

17.10 Use with to Open a File and Read Data from It

• Problem: Write a Python program to use with to open a file and read data from it.
• Code:python
with open('sample.txt', 'r') as f:
    for line in f:
        print(line, end="")
Use code with caution.
• Output:text
I am a learner
Python is attractive
Use code with caution.

Pickling


17.11 Create an Emp Class with Employee Details as Instance Variables (emp.py)

• Problem: Write a Python program to create an Emp class with employee details as instance variables.
• Code:python
# Save this file as emp.py
class Emp:
    def __init__(self, id, name, sal):
        self.id = id
        self.name = name
        self.sal = sal

    def display(self):
        print(f"{self.id:5d} {self.name:20s} {self.sal:10.2f}")
Use code with caution.
• Output:text
# Module emp.py saved successfully (used by pickling & unpickling programs)
Use code with caution.

17.12 Pickle Emp Class Objects

• Problem: Write a Python program to pickle Emp class objects.
• Code:python
import emp, pickle

f = open('emp.dat', 'wb')
n = int(input('How many employees? '))

for i in range(n):
    id = int(input('Enter id: '))
    name = input('Enter name: ')
    sal = float(input('Enter salary: '))
    e = emp.Emp(id, name, sal)
    pickle.dump(e, f)

f.close()
print("Objects pickled into emp.dat")
Use code with caution.
• Output:text
How many employees? 2
Enter id: 101
Enter name: Anil Kumar
Enter salary: 25000
Enter id: 102
Enter name: Suma Devi
Enter salary: 32000
Objects pickled into emp.dat
Use code with caution.

17.13 Unpickle Emp Class Objects

• Problem: Write a Python program to unpickle Emp class objects.
• Code:python
import emp, pickle

f = open('emp.dat', 'rb')
print('Employees details:')
while True:
    try:
        obj = pickle.load(f)
        obj.display()
    except EOFError:
        print('End of file reached...')
        break
f.close()
Use code with caution.
• Output:text
Employees details:
  101 Anil Kumar             25000.00
  102 Suma Devi              32000.00
End of file reached...
Use code with caution.

Binary Files


17.14 Create a Binary File and Store Records

• Problem: Write a Python program to create a binary file and store records.
• Code:python
reclen = 20
with open("cities.bin", "wb") as f:
    n = int(input('How many entries? '))
    for i in range(n):
        city = input('Enter city name: ')
        ln = len(city)
        city = city + (reclen - ln) * ' '
        city = city.encode()
        f.write(city)
print("Binary records saved in cities.bin")
Use code with caution.
• Output:text
How many entries? 3
Enter city name: Delhi
Enter city name: Mumbai
Enter city name: Hyderabad
Binary records saved in cities.bin
Use code with caution.

17.15 Randomly Access a Record from a Binary File

• Problem: Write a Python program to randomly access a record from a binary file.
• Code:python
reclen = 20
with open("cities.bin", "rb") as f:
    n = int(input('Enter record number: '))
    f.seek(reclen * (n - 1))
    s = f.read(reclen)
    print(s.decode().strip())
Use code with caution.
• Output:text
Enter record number: 3
Hyderabad
Use code with caution.

17.16 Search for a City Name in a File and Display the Record Number Containing It

• Problem: Write a Python program to search for a city name in a file and display the record number containing it.
• Code:python
import os

reclen = 20
size = os.path.getsize('cities.bin')
n = int(size / reclen)

with open('cities.bin', 'rb') as f:
    name = input('Enter city name to search: ').encode()
    position = 0
    found = False
    for i in range(n):
        f.seek(position)
        s = f.read(20)
        if name in s:
            print('Found at record no:', i + 1)
            found = True
        position += reclen
    if not found:
        print('City not found')
Use code with caution.
• Output:text
Enter city name to search: Mumbai
Found at record no: 2
Use code with caution.

17.17 Update/Modify a Record in a Binary File

• Problem: Write a Python program to update/modify a record in a binary file.
• Code:python
import os

reclen = 20
size = os.path.getsize('cities.bin')
n = int(size / reclen)

with open('cities.bin', 'r+b') as f:
    name = input('Enter city name to update: ').encode()
    newname = input('Enter new city name: ')
    newname = newname + (reclen - len(newname)) * ' '
    newname = newname.encode()

    position = 0
    found = False
    for i in range(n):
        f.seek(position)
        s = f.read(20)
        if name in s:
            print('Updated record no:', i + 1)
            found = True
            f.seek(-20, 1)
            f.write(newname)
        position += reclen
    if not found:
        print('City not found')
Use code with caution.
• Output:text
Enter city name to update: Delhi
Enter new city name: New Delhi
Updated record no: 1
Use code with caution.

17.18 Delete a Specific Record from a Binary File

• Problem: Write a Python program to delete a specific record from a binary file.
• Code:python
import os

reclen = 20
size = os.path.getsize('cities.bin')
n = int(size / reclen)

f1 = open('cities.bin', 'rb')
f2 = open('file2.bin', 'wb')

city = input('Enter city name to delete: ')
city = (city + (reclen - len(city)) * ' ').encode()

for i in range(n):
    s = f1.read(reclen)
    if s != city:
        f2.write(s)

print('Record deleted.')
f1.close()
f2.close()
os.remove('cities.bin')
os.rename('file2.bin', 'cities.bin')
Use code with caution.
• Output:text
Enter city name to delete: Mumbai
Record deleted.
Use code with caution.

17.19 Create a Phone Book Containing Names and Phone Numbers

• Problem: Write a Python program to create a phone book containing names and phone numbers.
• Code:python
with open("phonebook.dat", "wb") as f:
    n = int(input('How many entries? '))
    for i in range(n):
        name = input('Enter name: ')
        phone = input('Enter phone no: ')
        name = name.encode()
        phone = phone.encode()
        f.write(name + b' ' + phone + b'\n')
print("Phone book saved to phonebook.dat")
Use code with caution.
• Output:text
How many entries? 2
Enter name: Ravi
Enter phone no: 9848012345
Enter name: Sita
Enter phone no: 9849054321
Phone book saved to phonebook.dat
Use code with caution.

17.20 Use mmap and Perform Various Operations on a Binary File

• Problem: Write a Python program to use mmap and perform various operations on a binary file.
• Code:python
import mmap

with open("phonebook.dat", "r+b") as f:
    mm = mmap.mmap(f.fileno(), 0)
    print("1. Display all entries")
    print("2. Display phone number by name")
    print("3. Modify an entry")
    ch = input("Your choice: ")

    if ch == '1':
        print(mm.read().decode())
    elif ch == '2':
        name = input('Enter name: ').encode()
        n = mm.find(name)
        n1 = n + len(name) + 1
        mm.seek(n1)
        print('Phone no:', mm.readline().decode().strip())
    elif ch == '3':
        name = input('Enter name: ').encode()
        n = mm.find(name)
        n1 = n + len(name) + 1
        mm.seek(n1)
        ph = input('Enter new phone no (same length): ').encode()
        mm[n1:n1 + len(ph)] = ph
        print("Updated successfully.")
    mm.close()
Use code with caution.
• Output:text
1. Display all entries
2. Display phone number by name
3. Modify an entry
Your choice: 2
Enter name: Ravi
Phone no: 9848012345
Use code with caution.

17.21 Compress the Contents of Files

• Problem: Write a Python program to compress the contents of files.
• Code:python
from zipfile import ZipFile, ZIP_DEFLATED

with ZipFile('test.zip', 'w', ZIP_DEFLATED) as f:
    f.write('myfile.txt')
    f.write('sample.txt')
print('test.zip file created.')
Use code with caution.
• Output:text
test.zip file created.
Use code with caution.

Directories


17.22 Display the Contents of Files Available in a Directory (Unzip)

• Problem: Write a Python program to display the contents of files available in a directory.
• Code:python
from zipfile import ZipFile

with ZipFile('test.zip', 'r') as z:
    print("Files in archive:", z.namelist())
    z.extractall('.')
print("Extracted all files to current directory.")
Use code with caution.
• Output:text
Files in archive: ['myfile.txt', 'sample.txt']
Extracted all files to current directory.
Use code with caution.

17.23 Display the Current Working Directory

• Problem: Write a Python program to display the current working directory.
• Code:python
import os

current = os.getcwd()
print('Current directory =', current)
Use code with caution.
• Output:text
Current directory = C:\Users\Student\PythonPrograms
Use code with caution.

17.24 Create a Subdirectory and Sub-Subdirectory

• Problem: Write a Python program to create a subdirectory and sub-subdirectory.
• Code:python
import os

os.mkdir('mysub')
os.mkdir('mysub/mysub2')
print("Created mysub and mysub/mysub2")
Use code with caution.
• Output:text
Created mysub and mysub/mysub2
Use code with caution.

17.25 Use makedirs() to Create Subdirectories

• Problem: Write a Python program using makedirs() to create subdirectories.
• Code:python
import os

os.makedirs('newsub/newsub2')
print("Created nested directories using makedirs()")
Use code with caution.
• Output:text
Created nested directories using makedirs()
Use code with caution.

17.26 Change to Another Directory

• Problem: Write a Python program to change to another directory.
• Code:python
import os

os.chdir('newsub/newsub2')
print('Current directory =', os.getcwd())
os.chdir('../..')
Use code with caution.
• Output:text
Current directory = C:\Users\Student\PythonPrograms\newsub\newsub2
Use code with caution.

17.27 Remove a Subdirectory

• Problem: Write a Python program to remove a subdirectory.
• Code:python
import os

os.rmdir('newsub/newsub2')
print("Removed newsub/newsub2")
Use code with caution.
• Output:text
Removed newsub/newsub2
Use code with caution.

17.28 Remove a Group of Directories from a Path

• Problem: Write a Python program to remove a group of directories from a path.
• Code:python
import os

os.removedirs('mysub/mysub2')
print("Removed mysub/mysub2 directory tree")
Use code with caution.
• Output:text
Removed mysub/mysub2 directory tree
Use code with caution.

17.29 Rename a Directory

• Problem: Write a Python program to rename a directory.
• Code:python
import os

os.rename('newsub', 'updated_sub')
print("Renamed newsub to updated_sub")
os.rmdir('updated_sub')
Use code with caution.
• Output:text
Renamed newsub to updated_sub
Use code with caution.

17.30 Display All Contents of the Current Directory

• Problem: Write a Python program to display all contents of the current directory.
• Code:python
import os

for dirpath, dirnames, filenames in os.walk('.'):
    print('Current path:', dirpath)
    print('Directories:', dirnames)
    print('Files:', filenames)
    print()
Use code with caution.
• Output:text
Current path: .
Directories: ['__pycache__']
Files: ['emp.py', 'myfile.txt', 'sample.txt', 'test.zip']
Use code with caution.

17.31 Display Python Program Files Available in the Current Directory

• Problem: Write a Python program to display Python program files available in the current directory.
• Code:python
import os

for f in os.listdir('.'):
    if f.endswith('.py'):
        print(f)
Use code with caution.
• Output:text
emp.py
Use code with caution.

===========================================================================================================================
**Chapter 18 — Regular Expressions**
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — REGULAR EXPRESSION PATTERNS & METHODS (CH. 18)    |
+-----------------------------------------------------------------------+

|  SEQUENCE CHARACTERS:                  QUANTIFIERS & ANCHORS:         |
|  \d -> Digit [0-9]                     +     -> 1 or more repetitions |
|  \D -> Non-digit                       *     -> 0 or more repetitions |
|  \w -> Alphanumeric [a-zA-Z0-9_]       ?     -> 0 or 1 repetition     |
|  \W -> Non-alphanumeric                {m,n} -> m to n repetitions    |
|  \s -> Whitespace                      ^ / \A -> Start of string      |
|  \b -> Word boundary                   $ / \Z -> End of string        |
|                                                                       |
|  CORE re FUNCTIONS:                                                   |
|  match()   -> Checks ONLY at the beginning of the string              |
|  search()  -> Returns the FIRST match anywhere in the string          |
|  findall() -> Returns a LIST of ALL non-overlapping matches           |
+-----------------------------------------------------------------------+



18.1 Use search() to Find Strings Starting with m and Having 3 Characters

• Problem: Write a Python program using search() to find strings starting with m and having exactly 3 characters.
• Code:python
import re

str_val = 'man sun mop run'
result = re.search(r'm\w\w', str_val)
if result:
    print(result.group())
Use code with caution.
• Output:text
man
Use code with caution.

18.2 Use findall() to Find Strings Starting with m and Having 3 Characters

• Problem: Write a Python program using findall() to find strings starting with m and having exactly 3 characters.
• Code:python
import re

str_val = 'man sun mop run'
result = re.findall(r'm\w\w', str_val)
print(result)
Use code with caution.
• Output:text
['man', 'mop']
Use code with caution.

18.3 Use match() to Find Strings Starting with m and Having 3 Characters

• Problem: Write a Python program using match() to find strings starting with m and having exactly 3 characters.
• Code:python
import re

str_val = 'man sun mop run'
result = re.match(r'm\w\w', str_val)
if result:
    print(result.group())
Use code with caution.
• Output:text
man
Use code with caution.

18.4 Split a String Wherever Non-Alphanumeric Characters Occur

• Problem: Write a Python program using regular expressions to split a string wherever one or more non-alphanumeric characters occur.
• Code:python
import re

str_val = 'This; is the: "Core" Python\'s book'
result = re.split(r'\W+', str_val)
print(result)
Use code with caution.
• Output:text
['This', 'is', 'the', 'Core', 'Python', 's', 'book']
Use code with caution.

18.5 Replace a String with a New String Using Regular Expressions

• Problem: Write a Python program using regular expressions to replace a string with a new string.
• Code:python
import re

str_val = 'Kumbhmela will be conducted at Ahmedabad in India.'
res = re.sub(r'Ahmedabad', 'Allahabad', str_val)
print(res)
Use code with caution.
• Output:text
Kumbhmela will be conducted at Allahabad in India.
Use code with caution.

18.6 Retrieve All Words Starting with a

• Problem: Write a Python program to retrieve all words starting with a.
• Code:python
import re

str_val = 'an apple a day keeps the doctor away'
result = re.findall(r'a[\w]*', str_val)
for word in result:
    print(word)
Use code with caution.
• Output:text
an
apple
a
ay
away
Use code with caution.

18.7 Retrieve All Words Starting with a Numeric Digit

• Problem: Write a Python program to retrieve all words starting with a numeric digit.
• Code:python
import re

str_val = 'The meeting will be conducted on 1st and 21st of every month'
result = re.findall(r'\d[\w]*', str_val)
for word in result:
    print(word)
Use code with caution.
• Output:text
1st
21st
Use code with caution.

18.8 Retrieve All Words Having Exactly 5 Characters

• Problem: Write a Python program to retrieve all words having exactly 5 characters.
• Code:python
import re

str_val = 'One two three four five six seven 8 9 10'
result = re.findall(r'\b\w{5}\b', str_val)
print(result)
Use code with caution.
• Output:text
['three', 'seven']
Use code with caution.

18.9 Use search() to Retrieve a Word Having Exactly 5 Characters

• Problem: Write a Python program using search() to retrieve a word having exactly 5 characters.
• Code:python
import re

str_val = 'One two three four five six seven 8 9 10'
result = re.search(r'\b\w{5}\b', str_val)
if result:
    print(result.group())
Use code with caution.
• Output:text
three
Use code with caution.

18.10 Retrieve All Words Satisfying a Specified Pattern (4 or More Characters)

• Problem: Write a Python program to retrieve all words satisfying a specified pattern.
• Code:python
import re

str_val = 'One two three four five six seven 8 9 10'
result = re.findall(r'\b\w{4,}\b', str_val)
print(result)
Use code with caution.
• Output:text
['three', 'four', 'five', 'seven']
Use code with caution.

18.11 Retrieve All Words Having 3, 4, or 5 Characters

• Problem: Write a Python program to retrieve all words having 3, 4, or 5 characters.
• Code:python
import re

str_val = 'One two three four five six seven 8 9 10'
result = re.findall(r'\b\w{3,5}\b', str_val)
print(result)
Use code with caution.
• Output:text
['One', 'two', 'three', 'four', 'five', 'six', 'seven']
Use code with caution.

18.12 Retrieve Only Single Digits

• Problem: Write a Python program to retrieve only single digits.
• Code:python
import re

str_val = 'One two three four five six seven 8 9 10'
result = re.findall(r'\b\d\b', str_val)
print(result)
Use code with caution.
• Output:text
['8', '9']
Use code with caution.

18.13 Retrieve the Last Word of a String

• Problem: Write a Python program to retrieve the last word of a string.
• Code:python
import re

str_val = 'one two three one two three'
result = re.findall(r't[\w]*\Z', str_val)
print(result)
Use code with caution.
• Output:text
['three']
Use code with caution.

18.14 Retrieve a Person's Phone Number Using Regular Expressions

• Problem: Write a Python program to retrieve a person's phone number using regular expressions.
• Code:python
import re

str_val = 'Nageswara Rao: 9706612345'
res = re.search(r'\d+', str_val)
if res:
    print(res.group())
Use code with caution.
• Output:text
9706612345
Use code with caution.

18.15 Extract Only Names and Not Numbers from a String

• Problem: Write a Python program to extract only names and not numbers from a string.
• Code:python
import re

str_val = 'Nageswara Rao: 9706612345'
res = re.search(r'\D+', str_val)
if res:
    print(res.group().rstrip(': '))
Use code with caution.
• Output:text
Nageswara Rao
Use code with caution.

18.16 Find All Words Starting with an or ak

• Problem: Write a Python program to find all words starting with an or ak.
• Code:python
import re

str_val = 'anil akhil anant arun arati arundhati abhijit ankur'
res = re.findall(r'a[nk][\w]*', str_val)
print(res)
Use code with caution.
• Output:text
['anil', 'akhil', 'anant', 'ankur']
Use code with caution.

18.17 Retrieve Dates of Birth from a String

• Problem: Write a Python program to retrieve dates of birth from a string.
• Code:python
import re

str_val = 'Vijay 20 1-5-2001, Rohit 21 22-10-1990, Sita 22 15-09-2000'
res = re.findall(r'\d{1,2}-\d{1,2}-\d{4}', str_val)
print(res)
Use code with caution.
• Output:text
['1-5-2001', '22-10-1990', '15-09-2000']
Use code with caution.

18.18 Search Whether a String Starts with He

• Problem: Write a Python program to search whether a string starts with He.
• Code:python
import re

str_val = "Hello World"
res = re.search(r"^He", str_val)
if res:
    print("String starts with 'He'")
else:
    print("String does not start with 'He'")
Use code with caution.
• Output:text
String starts with 'He'
Use code with caution.

18.19 Search for a Word at the End of a String

• Problem: Write a Python program to search for a word at the end of a string.
• Code:python
import re

str_val = "Hello World"
res = re.search(r"World$", str_val)
if res:
    print("String ends with 'World'")
else:
    print("String does not end with 'World'")
Use code with caution.
• Output:text
String ends with 'World'
Use code with caution.

18.20 Search at the End of a String While Ignoring Case

• Problem: Write a Python program to search at the end of a string while ignoring case.
• Code:python
import re

str_val = "Hello World"
res = re.search(r"world$", str_val, re.IGNORECASE)
if res:
    print("String ends with 'world'")
else:
    print("String does not end with 'world'")
Use code with caution.
• Output:text
String ends with 'world'
Use code with caution.

18.21 Retrieve Marks and Names from a String

• Problem: Write a Python program to retrieve marks and names from a string.
• Code:python
import re

str_val = 'Rahul got 75 marks, Vijay got 55 marks, Subbu got 98 marks.'
marks = re.findall(r'\d{2}', str_val)
print("Marks:", marks)

names = re.findall(r'[A-Z][a-z]*', str_val)
print("Names:", names)
Use code with caution.
• Output:text
Marks: ['75', '55', '98']
Names: ['Rahul', 'Vijay', 'Subbu']
Use code with caution.

18.22 Retrieve Timings Ending in Either am or pm

• Problem: Write a Python program to retrieve timings ending in either am or pm.
• Code:python
import re

str_val = 'The meeting may be at 8am or 9am or 4pm or 5pm'
res = re.findall(r'\d{1,2}[ap]m', str_val)
print(res)
Use code with caution.
• Output:text
['8am', '9am', '4pm', '5pm']
Use code with caution.

18.23 Retrieve Email IDs from a Text

• Problem: Write a Python program to retrieve email IDs from a text.
• Code:python
import re

text = "Please contact us at support@example.com or sales_team@company.org for help."
emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', text)
print("Email IDs:", emails)
Use code with caution.
• Output:text
Email IDs: ['support@example.com', 'sales_team@company.org']
Use code with caution.

18.24 Retrieve Data from a File Using Regular Expressions and Write It into Another File

• Problem: Write a Python program to retrieve data from a file using regular expressions and write it into another file.
• Code:python
import re

# Create sample input file
with open('mails.txt', 'w') as f:
    f.write("Raju raju123@gmail.com\nVani vani.k@yahoo.com\n")

with open('mails.txt', 'r') as f1, open('newfile.txt', 'w') as f2:
    for line in f1:
        res = re.findall(r'\S+@\S+', line)
        if len(res) > 0:
            f2.write(res[0] + "\n")

with open('newfile.txt', 'r') as f2:
    print("Extracted emails saved to newfile.txt:")
    print(f2.read().strip())
Use code with caution.
• Output:text
Extracted emails saved to newfile.txt:
raju123@gmail.com
vani.k@yahoo.com
Use code with caution.

18.25 Retrieve Information from an HTML File Using Regular Expressions

• Problem: Write a Python program to retrieve information from an HTML file using regular expressions.
• Code:python
import re

html_content = """
<table>
<tr><td>1</td><td>Laptop</td><td>55000.00</td></tr>
<tr><td>2</td><td>Mobile</td><td>18500.50</td></tr>
</table>
"""
with open('data.html', 'w') as f:
    f.write(html_content)

with open('data.html', 'r') as f:
    for line in f:
        res = re.findall(r'<td>(.*?)</td>', line)
        if res:
            print(f"Id: {res[0]}, Item: {res[1]}, Price: {res[2]}")
Use code with caution.
• Output:text
Id: 1, Item: Laptop, Price: 55000.00
Id: 2, Item: Mobile, Price: 18500.50
Use code with caution.
====================================================================================================================
**Chapter 19 — Data Structures in Python**

+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — LINKED LIST, STACK, QUEUE & DEQUE (CHAPTER 19)    |
+-----------------------------------------------------------------------+

|  1. Linked List:  [10 | *-]---> [20 | *-]---> [30 | None]             |
|                                                                       |
|  2. Stack (LIFO - Last In, First Out):                                |
|     push(30) ---> [ 30 ] <--- pop()                                   |
|                   [ 20 ]                                              |
|                   [ 10 ]                                              |
|                                                                       |
|  3. Queue (FIFO - First In, First Out):                               |
|     Front <--- [ 10 | 20 | 30 ] <--- Rear                             |
|     pop(0)                           append()                         |
|                                                                       |
|  4. Deque (Double-Ended Queue):                                       |
|     appendleft() / popleft() <---> [ 10 | 20 | 30 ] <---> append()/pop|
+-----------------------------------------------------------------------+


9.1 Create a Linked List and Perform Operations on It

• Problem: Write a Python program to create a linked list and perform operations on it.
• Code:python
ll = []
ll.append("America")
ll.append("Japan")
ll.append("India")
print("The existing list:", ll)

choice = 0
while choice < 5:
    print("\nLINKED LIST OPERATIONS")
    print("1 Add element")
    print("2 Remove element")
    print("3 Replace element")
    print("4 Search for element")
    print("5 Exit")
    choice = int(input("Your choice: "))

    if choice == 1:
        element = input("Enter element: ")
        pos = int(input("At what position? "))
        ll.insert(pos, element)
    elif choice == 2:
        try:
            element = input("Enter element: ")
            ll.remove(element)
        except ValueError:
            print("Element not found")
    elif choice == 3:
        element = input("Enter new element: ")
        pos = int(input("At what position? "))
        ll.pop(pos)
        ll.insert(pos, element)
    elif choice == 4:
        element = input("Enter element: ")
        try:
            pos = ll.index(element)
            print("Element found at position:", pos)
        except ValueError:
            print("Element not found")
    else:
        break
    print("List =", ll)
Use code with caution.
• Output:text
The existing list: ['America', 'Japan', 'India']

LINKED LIST OPERATIONS
1 Add element
2 Remove element
3 Replace element
4 Search for element
5 Exit
Your choice: 1
Enter element: Germany
At what position? 1
List = ['America', 'Germany', 'Japan', 'India']

LINKED LIST OPERATIONS
...
Your choice: 5
Use code with caution.

19.2 Create a Stack Class That Performs Important Stack Operations (stack.py)

• Problem: Write a Python program to create a Stack class that performs important stack operations.
• Code:python
# Save this file as stack.py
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
Use code with caution.
• Output:text
# Module stack.py saved successfully (imported in Program 19.3)
Use code with caution.

19.3 Perform Various Operations on a Stack Using the Stack Class

• Problem: Write a Python program to perform various operations on a stack using the Stack class.
• Code:python
from stack import Stack

s = Stack()
choice = 0
while choice < 5:
    print("\nSTACK OPERATIONS")
    print("1 Push element")
    print("2 Pop element")
    print("3 Peep element")
    print("4 Search for element")
    print("5 Exit")
    choice = int(input("Your choice: "))

    if choice == 1:
        element = int(input("Enter element: "))
        s.push(element)
    elif choice == 2:
        element = s.pop()
        if element == -1:
            print("The stack is empty")
        else:
            print("Popped element =", element)
    elif choice == 3:
        element = s.peep()
        print("Topmost element =", element)
    elif choice == 4:
        element = int(input("Enter element: "))
        pos = s.search(element)
        if pos == -1:
            print("The stack is empty")
        elif pos == -2:
            print("Element not found in the stack")
        else:
            print("Element found at position:", pos)
    else:
        break
    print("Stack =", s.display())
Use code with caution.
• Output:text
STACK OPERATIONS
1 Push element
2 Pop element
3 Peep element
4 Search for element
5 Exit
Your choice: 1
Enter element: 10
Stack = [10]

STACK OPERATIONS
...
Your choice: 1
Enter element: 20
Stack = [10, 20]

STACK OPERATIONS
...
Your choice: 2
Popped element = 20
Stack = [10]

STACK OPERATIONS
...
Your choice: 5
Use code with caution.

19.4 Create a Queue Class Using List Methods (que1.py)

• Problem: Write a Python program to create a Queue class using list methods.
• Code:python
# Save this file as que1.py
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
Use code with caution.
• Output:text
# Module que1.py saved successfully (imported in Program 19.5)
Use code with caution.

19.5 Perform Operations on a Queue

• Problem: Write a Python program to perform operations on a queue.
• Code:python
from que1 import Queue

q = Queue()
choice = 0
while choice < 4:
    print("\nQUEUE OPERATIONS")
    print("1 Add element")
    print("2 Delete element")
    print("3 Search for element")
    print("4 Exit")
    choice = int(input("Your choice: "))

    if choice == 1:
        element = float(input("Enter element: "))
        q.add(element)
    elif choice == 2:
        element = q.delete()
        if element == -1:
            print("The queue is empty")
        else:
            print("Removed element =", element)
    elif choice == 3:
        element = float(input("Enter element: "))
        pos = q.search(element)
        if pos == -1:
            print("The queue is empty")
        elif pos == -2:
            print("Element not found in the queue")
        else:
            print("Element found at position:", pos)
    else:
        break
    print("Queue =", q.display())
Use code with caution.
• Output:text
QUEUE OPERATIONS
1 Add element
2 Delete element
3 Search for element
4 Exit
Your choice: 1
Enter element: 10.5
Queue = [10.5]

QUEUE OPERATIONS
...
Your choice: 1
Enter element: 25.0
Queue = [10.5, 25.0]

QUEUE OPERATIONS
...
Your choice: 2
Removed element = 10.5
Queue = [25.0]

QUEUE OPERATIONS
...
Your choice: 4
Use code with caution.

19.6 Create and Use deque

• Problem: Write a Python program to create and use deque.
• Code:python
from collections import deque

d = deque()
choice = 0
while choice < 7:
    print("\nDEQUE OPERATIONS")
    print("1 Add element at front")
    print("2 Add element at rear")
    print("3 Remove element at front")
    print("4 Remove element at rear")
    print("5 Remove element in the middle")
    print("6 Search for element")
    print("7 Exit")
    choice = int(input("Your choice: "))

    if choice == 1:
        element = input("Enter element: ")
        d.appendleft(element)
    elif choice == 2:
        element = input("Enter element: ")
        d.append(element)
    elif choice == 3:
        if len(d) == 0:
            print("Deque is empty")
        else:
            print("Removed element =", d.popleft())
    elif choice == 4:
        if len(d) == 0:
            print("Deque is empty")
        else:
            print("Removed element =", d.pop())
    elif choice == 5:
        element = input("Enter element: ")
        try:
            d.remove(element)
        except ValueError:
            print("Element not found")
    elif choice == 6:
        element = input("Enter element: ")
        c = d.count(element)
        print("No. of times the element found:", c)
    else:
        break
    print("Deque =", list(d))
Use code with caution.
• Output:text
DEQUE OPERATIONS
1 Add element at front
2 Add element at rear
...
Your choice: 1
Enter element: A
Deque = ['A']
Your choice: 2
Enter element: B
Deque = ['A', 'B']
Your choice: 7
Use code with caution.
===========================================================================================

**Chapter 20 — Date and Time**
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — TIME, DATETIME & STRFTIME FORMATS (CHAPTER 20)    |
+-----------------------------------------------------------------------+

|  Epoch (Jan 1, 1970 00:00:00 UTC)                                     |
|     |                                                                 |
|     +---> time.time()       ---> Seconds elapsed (float)              |
|     +---> time.localtime()  ---> struct_time (tm_year, tm_mon, ...)   |
|                                                                       |
|  Common strftime() Format Codes:                                      |
|  %d -> Day (01-31)     %m -> Month (01-12)     %Y -> Year (2026)      |
|  %A -> Weekday (Friday)%B -> Month (December)  %j -> Day of year (352)|
|  %H -> Hour (24-hr)    %I -> Hour (12-hr)      %M -> Minute  %p AM/PM |
+-----------------------------------------------------------------------+



20.1 Measure Time in Seconds Since the Epoch

• Problem: Write a Python program to measure time in seconds since the epoch.
• Code:python
import time

epoch = time.time()
print("Seconds since epoch:", epoch)
Use code with caution.
• Output:text
Seconds since epoch: 1797607500.4512
Use code with caution.

20.2 Get Date and Time from Epoch Time

• Problem: Write a Python program to get date and time from epoch time.
• Code:python
import time

t = time.localtime(1797607500.4512)
d = t.tm_mday
m = t.tm_mon
y = t.tm_year
print(f"Current date is: {d} - {m} - {y}")

h = t.tm_hour
mi = t.tm_min
s = t.tm_sec
print(f"Current time is: {h} : {mi} : {s}")
Use code with caution.
• Output:text
Current date is: 18 - 12 - 2026
Current time is: 15 : 25 : 0
Use code with caution.

20.3 Convert Epoch Time into Corresponding Date and Time (ctime())

• Problem: Write a Python program to convert epoch time into corresponding date and time.
• Code:python
import time

t = time.ctime(1797607500.4512)
print("Date and time:", t)
Use code with caution.
• Output:text
Date and time: Fri Dec 18 15:25:00 2026
Use code with caution.

20.4 Display the Current Date and Time Using ctime()

• Problem: Write a Python program to display the current date and time using ctime().
• Code:python
import time

t = time.ctime()
print("Current date and time:", t)
Use code with caution.
• Output:text
Current date and time: Fri Dec 18 20:55:00 2026
Use code with caution.

20.5 Display the Local Date and Time

• Problem: Write a Python program to display the local date and time.
• Code:python
from datetime import datetime

now = datetime.now()
print("Now =", now)
print(f"Date now = {now.day}/{now.month}/{now.year}")
print(f"Time now = {now.hour}:{now.minute}:{now.second}")
Use code with caution.
• Output:text
Now = 2026-12-18 20:55:00.123456
Date now = 18/12/2026
Time now = 20:55:0
Use code with caution.

20.6 Display Today's Date and Time

• Problem: Write a Python program to display today's date and time.
• Code:python
from datetime import datetime, date

tdm = datetime.today()
print("Today's date and time =", tdm)

td = date.today()
print("Today's date =", td)
Use code with caution.
• Output:text
Today's date and time = 2026-12-18 20:55:00.123456
Today's date = 2026-12-18
Use code with caution.

20.7 Create a datetime Object by Combining date and time Objects

• Problem: Write a Python program to create a datetime object by combining date and time objects.
• Code:python
from datetime import date, time, datetime

d = date(2026, 12, 18)
t = time(15, 30)
dt = datetime.combine(d, t)
print("Combined datetime:", dt)
Use code with caution.
• Output:text
Combined datetime: 2026-12-18 15:30:00
Use code with caution.

20.8 Create a datetime Object and Modify Its Contents

• Problem: Write a Python program to create a datetime object and modify its contents.
• Code:python
from datetime import datetime

dt1 = datetime(year=2026, month=6, day=24, hour=15, minute=30)
print("Original:", dt1)

dt2 = dt1.replace(year=2027, hour=20, minute=45)
print("Modified:", dt2)
Use code with caution.
• Output:text
Original: 2026-06-24 15:30:00
Modified: 2027-06-24 20:45:00
Use code with caution.

20.9 Convert a Date into a Required String Format

• Problem: Write a Python program to convert a date into a required string format.
• Code:python
from datetime import date

td = date.today()
print("Default format:", td)
s = td.strftime("%d, %B, %Y")
print("Formatted date:", s)
Use code with caution.
• Output:text
Default format: 2026-12-18
Formatted date: 18, December, 2026
Use code with caution.

20.10 Find the Day of the Year and Weekday Name

• Problem: Write a Python program to find the day of the year and weekday name.
• Code:python
from datetime import date

td = date.today()
s1 = td.strftime("%j")
print("Today is", s1, "th day of the current year")

s2 = td.strftime("%A")
print("It is", s2)
Use code with caution.
• Output:text
Today is 352 th day of the current year
It is Friday
Use code with caution.

20.11 Format Time Using strftime()

• Problem: Write a Python program to format time using strftime().
• Code:python
from datetime import datetime

dt = datetime.now()
print("Current time:", dt)
print("Formatted time:", dt.strftime("%H:%M:%S"))
Use code with caution.
• Output:text
Current time: 2026-12-18 20:55:00.123456
Formatted time: 20:55:00
Use code with caution.

20.12 Accept a Date and Display the Day of the Week

• Problem: Write a Python program to accept a date and display the day of the week.
• Code:python
from datetime import date

d, m, y = [int(x) for x in input("Enter a date (dd/mm/yyyy): ").split('/')]
dt = date(y, m, d)
print(dt.strftime("Day %w of the week. This is %A"))
Use code with caution.
• Output:text
Enter a date (dd/mm/yyyy): 15/08/1947
Day 5 of the week. This is Friday
Use code with caution.

20.13 Find the Difference in Days, Weeks, and Months Between Two Dates

• Problem: Write a Python program to find the difference in days, weeks, and months between two dates.
• Code:python
from datetime import date

d1, m1, y1 = [int(x) for x in input("Enter first date (dd/mm/yyyy): ").split('/')]
d2, m2, y2 = [int(x) for x in input("Enter second date (dd/mm/yyyy): ").split('/')]

dt1 = date(y1, m1, d1)
dt2 = date(y2, m2, d2)

dt = dt1 - dt2
print("Days difference =", dt)

weeks, days = divmod(dt.days, 7)
print("Weeks difference =", weeks)

months, days = divmod(dt.days, 30)
print("Months difference =", months)
Use code with caution.
• Output:text
Enter first date (dd/mm/yyyy): 18/12/2026
Enter second date (dd/mm/yyyy): 18/06/2026
Days difference = 183 days, 0:00:00
Weeks difference = 26
Months difference = 6
Use code with caution.

20.14 Find the Difference Between Two Dates Including Time

• Problem: Write a Python program to find the difference between two dates including time.
• Code:python
from datetime import datetime

d1 = datetime(2020, 6, 25, 8, 0, 25)
d2 = datetime(2026, 5, 20, 7, 55, 15)

diff = d2 - d1
print("Difference is:", diff)

weeks, days = divmod(diff.days, 7)
hrs, secs = divmod(diff.seconds, 3600)
mins = secs // 60
secs = secs % 60
print(f"Difference is {weeks} weeks, {days} days, {hrs} hours, {mins} minutes and {secs} seconds")
Use code with caution.
• Output:text
Difference is: 2154 days, 23:54:50
Difference is 307 weeks, 5 days, 23 hours, 54 minutes and 50 seconds
Use code with caution.

20.15 Find a Future Date and Time from an Existing Date and Time

• Problem: Write a Python program to find a future date and time from an existing date and time.
• Code:python
from datetime import datetime, timedelta

d1 = datetime(2026, 4, 29, 16, 45, 0)
period1 = timedelta(days=10, seconds=10, minutes=20, hours=12)
print("The new date and time is:", d1 + period1)
Use code with caution.
• Output:text
The new date and time is: 2026-05-10 05:05:10
Use code with caution.

20.16 Display the Next 10 Dates Continuously

• Problem: Write a Python program to display the next 10 dates continuously.
• Code:python
from datetime import date, timedelta

d = date.today()
for x in range(1, 11):
    nextdate = d + timedelta(days=x)
    print(nextdate)
Use code with caution.
• Output:text
2026-12-19
2026-12-20
...
2026-12-28
Use code with caution.

20.17 Accept the Dates of Birth of Two Persons and Determine Who is Older

• Problem: Write a Python program to accept the dates of birth of two persons and determine who is older.
• Code:python
from datetime import date

d1, m1, y1 = [int(x) for x in input("Enter person1's DOB (dd/mm/yyyy): ").split('/')]
b1 = date(y1, m1, d1)

d2, m2, y2 = [int(x) for x in input("Enter person2's DOB (dd/mm/yyyy): ").split('/')]
b2 = date(y2, m2, d2)

if b1 == b2:
    print("Both persons are of equal age")
elif b1 > b2:
    print("The second person is older")
else:
    print("The first person is older")
Use code with caution.
• Output:text
Enter person1's DOB (dd/mm/yyyy): 10/05/1995
Enter person2's DOB (dd/mm/yyyy): 22/08/1992
The second person is older
Use code with caution.

20.18 Sort a Group of Dates in Ascending Order

• Problem: Write a Python program to sort a group of dates in ascending order.
• Code:python
from datetime import date

group = []
n = int(input("How many dates? "))
for i in range(n):
    d, m, y = [int(x) for x in input("Enter a date (dd/mm/yyyy): ").split('/')]
    dt = date(y, m, d)
    group.append(dt)

group.sort()
print("Sorted dates:")
for d in group:
    print(d)
Use code with caution.
• Output:text
How many dates? 3
Enter a date (dd/mm/yyyy): 15/08/2026
Enter a date (dd/mm/yyyy): 26/01/2026
Enter a date (dd/mm/yyyy): 02/10/2026
Sorted dates:
2026-01-26
2026-08-15
2026-10-02
Use code with caution.

20.19 Generate Random Numbers in a Range with a Time Delay Between Numbers

• Problem: Write a Python program to generate random numbers in a range with a time delay between numbers.
• Code:python
import random, time

for i in range(5):
    num = random.randrange(100, 200, 5)
    print(num)
    time.sleep(0.5)
Use code with caution.
• Output:text
145
110
185
125
190
Use code with caution.

20.20 Find the Execution Time of a Program

• Problem: Write a Python program to find the execution time of a program.
• Code:python
from time import perf_counter

t1 = perf_counter()
i, total = 0, 0
while i < 1000000:
    total += i
    i += 1
t2 = perf_counter()

print(f"Execution time = {t2 - t1:.6f} seconds")
Use code with caution.
• Output:text
Execution time = 0.084120 seconds
Use code with caution.

20.21 Accept a Year and Determine Whether It is a Leap Year

• Problem: Write a Python program to accept a year and determine whether it is a leap year.
• Code:python
from calendar import isleap

y = int(input("Enter year: "))
if isleap(y):
    print(y, "is a leap year")
else:
    print(y, "is not a leap year")
Use code with caution.
• Output:text
Enter year: 2024
2024 is a leap year
Use code with caution.

20.22 Display the Calendar for a Given Month and Year

• Problem: Write a Python program to display the calendar for a given month and year.
• Code:python
from calendar import month

yy = int(input("Enter year: "))
mm = int(input("Enter month: "))
print(month(yy, mm))
Use code with caution.
• Output:text
Enter year: 2026
Enter month: 12
   December 2026
Mo Tu We Th Fr Sa Su
    1  2  3  4  5  6
 7  8  9 10 11 12 13
14 15 16 17 18 19 20
21 22 23 24 25 26 27
28 29 30 31
Use code with caution.

20.23 Display the Calendar for All Months of a Given Year

• Problem: Write a Python program to display the calendar for all months of a given year.
• Code:python
from calendar import calendar

year = int(input("Enter year: "))
print(calendar(year, 2, 1, 8, 3))
Use code with caution.
• Output:text
Enter year: 2026
                                  2026

      January                   February                   March
Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su
          1  2  3  4                         1                         1
...
Use code with caution.

Chapter 21 — Threads
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — THREAD LIFECYCLE, LOCKS & PRODUCER-CONSUMER (21)  |
+-----------------------------------------------------------------------+

|  1. Thread Execution Flow:                                            |
|     t = Thread(target=fn) ---> t.start() ---> [ Running ] ---> Exit   |
|                                                  |                    |
|                                            t.join() waits             |
|                                                                       |
|  2. Thread Synchronization & Communication:                           |
|     Lock()      -> l.acquire() ... critical section ... l.release()   |
|     Condition() -> Consumer calls wait() | Producer calls notify()    |
|     Queue()     -> Thread-safe FIFO buffer: q.put()  --->  q.get()    |
|     Daemon      -> t.daemon = True (exits when main thread finishes)  |
+-----------------------------------------------------------------------+

============================================================================================================================

**21.1 Find the Currently Running Thread**

• Problem: Write a Python program to find the currently running thread.
• Code:```python
import threading
print("Let us find the current thread")
print("Currently running thread:", threading.current_thread().name)
if threading.current_thread() == threading.main_thread():
print("The current thread is the main thread")
else:
print("The current thread is not main thread")
*   **Output:**```text
Let us find the current thread
Currently running thread: MainThread
The current thread is the main thread


21.2 Create a Thread and Use It to Run a Function

• Problem: Write a Python program to create a thread and use it to run a function.
• Code:```python
from threading import Thread
def display():
print("Hello I am running")
for i in range(5):
t = Thread(target=display)
t.start()
*   **Output:**```text
Hello I am running
Hello I am running
Hello I am running
Hello I am running
Hello I am running


21.3 Pass Arguments to a Function and Execute It Using a Thread

• Problem: Write a Python program to pass arguments to a function and execute it using a thread.
• Code:```python
from threading import Thread
def display(str_val):
print(str_val)
for i in range(5):
t = Thread(target=display, args=('Hello',))
t.start()
*   **Output:**```text
Hello
Hello
Hello
Hello
Hello


21.4 Create a Thread by Making a Class a Subclass of Thread

• Problem: Write a Python program to create a thread by making a class a subclass of Thread.
• Code:```python
from threading import Thread
class MyThread(Thread):
def run(self):
for i in range(1, 6):
print(i)
t1 = MyThread()
t1.start()
t1.join()
*   **Output:**```text
1
2
3
4
5


21.5 Create a Thread That Accesses Instance Variables of a Class

• Problem: Write a Python program to create a thread that accesses instance variables of a class.
• Code:```python
from threading import Thread
class MyThread(Thread):
def init(self, str_val):
Thread.init(self)
self.str = str_val
def run(self):
print(self.str)
t1 = MyThread('Hello')
t1.start()
t1.join()
*   **Output:**```text
Hello


21.6 Create a Thread That Acts on an Object of a Class Not Derived from Thread

• Problem: Write a Python program to create a thread that acts on an object of a class that is not derived from Thread.
• Code:```python
from threading import Thread
class MyThread:
def init(self, str_val):
self.str = str_val
def display(self, x, y):
print(self.str)
print('The args are:', x, y)
obj = MyThread('Hello')
t1 = Thread(target=obj.display, args=(1, 2))
t1.start()
t1.join()
*   **Output:**```text
Hello
The args are: 1 2


21.7 Single Tasking Using a Thread That Prepares Tea

• Problem: Write a Python program demonstrating single tasking using a thread that prepares tea.
• Code:```python
from threading import Thread
from time import sleep
class MyThread:
def prepareTea(self):
self.task1()
self.task2()
self.task3()
def task1(self):
print('Boil milk and tea powder for 5 minutes...', end='')
sleep(1)
print('Done')
def task2(self):
print('Add sugar and boil for 3 minutes...', end='')
sleep(1)
print('Done')
def task3(self):
print('Filter it and serve...', end='')
print('Done')
obj = MyThread()
t = Thread(target=obj.prepareTea)
t.start()
t.join()
*   **Output:**```text
Boil milk and tea powder for 5 minutes...Done
Add sugar and boil for 3 minutes...Done
Filter it and serve...Done


21.8 Perform Two Tasks Simultaneously Using Two Threads

• Problem: Write a Python program that performs two tasks simultaneously using two threads.
• Code:```python
from threading import Thread
from time import sleep
class Theatre:
def init(self, str_val):
self.str = str_val
def movieshow(self):
for i in range(1, 6):
print(self.str, ":", i)
sleep(0.1)
obj1 = Theatre('Cut ticket')
obj2 = Theatre('Show chair')
t1 = Thread(target=obj1.movieshow)
t2 = Thread(target=obj2.movieshow)
t1.start()
t2.start()
t1.join()
t2.join()
*   **Output:**```text
Cut ticket : 1
Show chair : 1
Cut ticket : 2
Show chair : 2
Cut ticket : 3
Show chair : 3
Cut ticket : 4
Show chair : 4
Cut ticket : 5
Show chair : 5


21.9 Two Threads Acting on the Same Method to Allot a Berth (Race Condition Demo)

• Problem: Write a Python program where two threads act on the same method to allot a berth to a passenger.
• Code:```python
from threading import Thread, current_thread
from time import sleep
class Railway:
def init(self, available):
self.available = available
def reserve(self, wanted):
print('Available no. of berths =', self.available)
if self.available >= wanted:
name = current_thread().name
print(f'{wanted} berths allotted for {name}')
sleep(1)
self.available -= wanted
else:
print('Sorry, no berths to allot')
obj = Railway(1)
t1 = Thread(target=obj.reserve, args=(1,), name='First Person')
t2 = Thread(target=obj.reserve, args=(1,), name='Second Person')
t1.start()
t2.start()
t1.join()
t2.join()
*   **Output:**```text
Available no. of berths = 1
1 berths allotted for First Person
Available no. of berths = 1
1 berths allotted for Second Person


21.10 Achieve Thread Synchronization Using Locks

• Problem: Write a Python program to achieve thread synchronization using locks.
• Code:```python
from threading import Thread, Lock, current_thread
from time import sleep
class Railway:
def init(self, available):
self.available = available
self.l = Lock()
def reserve(self, wanted):
self.l.acquire()
print('Available no. of berths =', self.available)
if self.available >= wanted:
name = current_thread().name
print(f'{wanted} berths allotted for {name}')
sleep(1)
self.available -= wanted
else:
print('Sorry, no berths to allot')
self.l.release()
obj = Railway(1)
t1 = Thread(target=obj.reserve, args=(1,), name='First Person')
t2 = Thread(target=obj.reserve, args=(1,), name='Second Person')
t1.start()
t2.start()
t1.join()
t2.join()
*   **Output:**```text
Available no. of berths = 1
1 berths allotted for First Person
Available no. of berths = 0
Sorry, no berths to allot


21.11 Demonstrate Deadlock of Threads Due to Locks

• Problem: Write a Python program to demonstrate deadlock of threads due to locks.
• Code:```python
from threading import Thread, Lock
from time import sleep
l1 = Lock()
l2 = Lock()
def bookticket():
l1.acquire()
print('Bookticket locked train')
sleep(1)
print('Bookticket wants to lock compartment')
l2.acquire()
print('Bookticket locked compartment')
l2.release()
l1.release()
print('Booking ticket done...')
def cancelticket():
l2.acquire()
print('Cancelticket locked compartment')
sleep(1)
print('Cancelticket wants to lock train')
l1.acquire()
print('Cancelticket locked train')
l1.release()
l2.release()
print('Cancellation of ticket done...')
t1 = Thread(target=bookticket)
t2 = Thread(target=cancelticket)
t1.start()
t2.start()
*   **Output:**```text
Bookticket locked train
Cancelticket locked compartment
Bookticket wants to lock compartment
Cancelticket wants to lock train
# Both threads wait indefinitely (Deadlock)


21.12 Logic to Avoid Deadlocks

• Problem: Write a Python program with logic to avoid deadlocks.
• Code:```python
from threading import Thread, Lock
from time import sleep
l1 = Lock()
l2 = Lock()
def bookticket():
l1.acquire()
print('Bookticket locked train')
sleep(0.5)
print('Bookticket wants to lock compartment')
l2.acquire()
print('Bookticket locked compartment')
l2.release()
l1.release()
print('Booking ticket done...')
def cancelticket():
l1.acquire()
print('Cancelticket locked train')
sleep(0.5)
print('Cancelticket wants to lock compartment')
l2.acquire()
print('Cancelticket locked compartment')
l2.release()
l1.release()
print('Cancellation of ticket done...')
t1 = Thread(target=bookticket)
t2 = Thread(target=cancelticket)
t1.start()
t2.start()
t1.join()
t2.join()
*   **Output:**```text
Bookticket locked train
Bookticket wants to lock compartment
Bookticket locked compartment
Booking ticket done...
Cancelticket locked train
Cancelticket wants to lock compartment
Cancelticket locked compartment
Cancellation of ticket done...


21.13 Producer and Consumer Threads Communicating Using a Boolean Variable

• Problem: Write a Python program where Producer and Consumer threads communicate using a Boolean variable.
• Code:```python
from threading import Thread
from time import sleep
class Producer:
def init(self):
self.lst = []
self.dataprodover = False
def produce(self):
for i in range(1, 11):
self.lst.append(i)
sleep(0.1)
print('Item produced...')
self.dataprodover = True
class Consumer:
def init(self, prod):
self.prod = prod
def consume(self):
while self.prod.dataprodover == False:
sleep(0.1)
print('Consumed items:', self.prod.lst)
p = Producer()
c = Consumer(p)
t1 = Thread(target=p.produce)
t2 = Thread(target=c.consume)
t1.start()
t2.start()
t1.join()
t2.join()
*   **Output:**```text
Item produced...
... (10 times)
Consumed items: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


21.14 Thread Communication Using notify() and wait() with a Condition Object

• Problem: Write a Python program demonstrating thread communication using notify() and wait() with a Condition object.
• Code:```python
from threading import Thread, Condition
from time import sleep
class Producer:
def init(self):
self.lst = []
self.cv = Condition()
def produce(self):
self.cv.acquire()
for i in range(1, 11):
self.lst.append(i)
sleep(0.1)
print('Item produced...')
self.cv.notify()
self.cv.release()
class Consumer:
def init(self, prod):
self.prod = prod
def consume(self):
self.prod.cv.acquire()
self.prod.cv.wait(timeout=0)
self.prod.cv.release()
print('Consumed items:', self.prod.lst)
p = Producer()
c = Consumer(p)
t1 = Thread(target=p.produce)
t2 = Thread(target=c.consume)
t1.start()
t2.start()
t1.join()
t2.join()
*   **Output:**```text
Item produced...
... (10 times)
Consumed items: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


21.15 Use a Queue for Thread Communication

• Problem: Write a Python program using a queue for thread communication.
• Code:```python
from threading import Thread
from time import sleep
from queue import Queue
class Producer:
def init(self):
self.q = Queue()
def produce(self):
for i in range(1, 6):
print('Producing item:', i)
self.q.put(i)
sleep(0.2)
class Consumer:
def init(self, prod):
self.prod = prod
def consume(self):
for i in range(1, 6):
print('Receiving item:', self.prod.q.get(i))
p = Producer()
c = Consumer(p)
t1 = Thread(target=p.produce)
t2 = Thread(target=c.consume)
t1.start()
t2.start()
t1.join()
t2.join()
*   **Output:**```text
Producing item: 1
Receiving item: 1
Producing item: 2
Receiving item: 2
Producing item: 3
Receiving item: 3
Producing item: 4
Receiving item: 4
Producing item: 5
Receiving item: 5


21.16 Demonstrate the Creation of a Daemon Thread

• Problem: Write a Python program to demonstrate the creation of a daemon thread.
• Code:```python
from threading import Thread
from time import sleep
def display():
for i in range(5):
print('Normal thread:', end='')
print(i + 1)
sleep(0.2)
def display_time():
while True:
print('Daemon thread running...')
sleep(0.3)
t = Thread(target=display)
t.start()
d = Thread(target=display_time)
d.daemon = True
d.start()
t.join()
print("Main and normal threads finished; daemon exits automatically.")
*   **Output:**```text
Normal thread:1
Daemon thread running...
Normal thread:2
Daemon thread running...
Normal thread:3
Normal thread:4
Daemon thread running...
Normal thread:5
Main and normal threads finished; daemon exits automatically.
=====================================================================================================================
**Chapter 22 — Graphical User Interface**


+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — TKINTER GUI WIDGET HIERARCHY & EVENTS (CH. 22)    |
+-----------------------------------------------------------------------+

|  [ Tk() Root Window ]  <--- root.mainloop() (Infinite Event Loop)     |
|         |                                                             |
|         +---> [ Frame / Canvas ]  (Containers for layout & drawing)   |
|                 |                                                     |
|                 +---> Widgets: Label, Button, Entry, Text, Spinbox,   |
|                 |              Checkbutton, Radiobutton, Listbox, Menu|
|                 |                                                     |
|                 +---> Event Binding:                                  |
|                       1. command=callback_fn                          |
|                       2. widget.bind("<Button-1>", event_handler)     |
+-----------------------------------------------------------------------+


22.1 Create a Root/Top-Level Window

• Problem: Write a Python program to create a root/top-level window.
• Code:python
from tkinter import *

root = Tk()
root.mainloop()
Use code with caution.
• Output:text
# Opens a default blank Tkinter top-level window titled 'tk'.
Use code with caution.

22.2 Create a Root Window with Options

• Problem: Write a Python program to create a root window with options.
• Code:python
from tkinter import *

root = Tk()
root.title("My Window")
root.geometry("400x300")
# root.wm_iconbitmap('myicon.ico')  # Uncomment if icon file exists
root.mainloop()
Use code with caution.
• Output:text
# Opens a 400x300 pixel Tkinter window titled 'My Window'.
Use code with caution.

22.3 Display Available Font Families

• Problem: Write a Python program to display available font families.
• Code:python
from tkinter import *
from tkinter import font

root = Tk()
list_fonts = list(font.families())
print("Available font families:")
for f in list_fonts[:10]:
    print(f)
root.destroy()
Use code with caution.
• Output:text
Available font families:
Arial
Calibri
Cambria
Consolas
Courier New
Georgia
Segoe UI
Tahoma
Times New Roman
Verdana
Use code with caution.

22.4 Create Various Shapes on a Canvas

• Problem: Write a GUI program to create various shapes on a canvas.
• Code:python
from tkinter import *

root = Tk()
c = Canvas(root, bg="blue", height=700, width=1200, cursor='pencil')

id1 = c.create_line(50, 50, 200, 50, 200, 150, width=4, fill="white")
id2 = c.create_oval(100, 100, 400, 300, width=5, fill="yellow", outline="red", activefill="green")
id3 = c.create_polygon(10, 10, 200, 200, 300, 200, width=3, fill="green", outline="red", smooth=1, activefill="lightblue")
id4 = c.create_rectangle(500, 200, 700, 600, width=2, fill="gray", outline="black", activefill="yellow")
fnt = ('Times', 40, 'bold italic underline')
id5 = c.create_text(500, 100, text="My canvas", font=fnt, fill="yellow", activefill="green")

c.pack()
root.mainloop()
Use code with caution.
• Output:text
# Displays a blue canvas containing a white polyline, yellow oval, green polygon, gray rectangle, and styled text.
Use code with caution.

22.5 Create Arcs in Different Shapes

• Problem: Write a Python program to create arcs in different shapes.
• Code:python
from tkinter import *

root = Tk()
c = Canvas(root, bg="white", height=700, width=1200)

id1 = c.create_arc(100, 100, 400, 300, width=3, start=270, extent=180, outline="red", style="pieslice")
id2 = c.create_arc(500, 100, 800, 300, width=3, start=90, extent=180, outline="red", style="pieslice")
id3 = c.create_arc(100, 400, 400, 600, width=3, start=0, extent=180, outline="blue", style="chord")
id4 = c.create_arc(500, 400, 800, 600, width=3, start=180, extent=180, outline="blue", style="chord")
id5 = c.create_arc(900, 400, 1200, 600, width=3, start=90, extent=90, outline="black", style="arc")

c.pack()
root.mainloop()
Use code with caution.
• Output:text
# Displays pieslice, chord, and open arc shapes in red, blue, and black on a white canvas.
Use code with caution.

22.6 Display Images on a Canvas

• Problem: Write a Python program to display images on a canvas.
• Code:python
from tkinter import *

root = Tk()
c = Canvas(root, bg="white", height=700, width=1200)

# Ensure cat.gif and lotus.gif exist in the working directory
file1 = PhotoImage(file="cat.gif")
file2 = PhotoImage(file="lotus.gif")

id1 = c.create_image(500, 200, anchor=NE, image=file1, activeimage=file2)
id2 = c.create_text(500, 500, text="This is a cat", font=('Helvetica', 30, 'bold'), fill='blue')

c.pack()
root.mainloop()
Use code with caution.
• Output:text
# Renders cat.gif on the canvas (switches to lotus.gif on mouse hover) with blue caption text below it.
Use code with caution.

22.7 Display Drawings on a Canvas

• Problem: Write a Python program to display drawings on a canvas.
• Code:python
from tkinter import *

root = Tk()
c = Canvas(root, bg="white", height=500, width=700)

c.create_oval(150, 100, 350, 300, fill="yellow", outline="black", width=3)
c.create_oval(200, 160, 225, 185, fill="black")
c.create_oval(275, 160, 300, 185, fill="black")
c.create_arc(200, 200, 300, 260, start=180, extent=180, style="arc", width=3)

c.pack()
root.mainloop()
Use code with caution.
• Output:text
# Draws a yellow smiley face with two black eyes and a curved smile on the canvas.
Use code with caution.

22.8 Display a Frame in the Root Window

• Problem: Write a GUI program to display a frame in the root window.
• Code:python
from tkinter import *

root = Tk()
root.title("My Frame")

f = Frame(root, height=400, width=500, bg="yellow", cursor="cross")
f.pack()

root.mainloop()
Use code with caution.
• Output:text
# Displays a 500x400 yellow rectangular Frame inside the root window with a crosshair cursor.
Use code with caution.

22.9 Create a Push Button and Bind It to an Event-Handler Function

• Problem: Write a Python program to create a push button and bind it to an event-handler function.
• Code:python
from tkinter import *

def buttonClick(self):
    print('You have clicked me')

root = Tk()
f = Frame(root, height=200, width=300)
f.propagate(0)
f.pack()

b = Button(f, text='My Button', width=15, height=2, bg='yellow', fg='blue', activebackground='green', activeforeground='red')
b.pack()
b.bind("<Button-1>", buttonClick)

root.mainloop()
Use code with caution.
• Output:text
# Clicking 'My Button' with the left mouse button prints in console:
You have clicked me
Use code with caution.

22.10 Create a Push Button and Bind It Using the command Option

• Problem: Write a Python program to create a push button and bind it using the command option.
• Code:python
from tkinter import *

def buttonClick():
    print('You have clicked me')

root = Tk()
f = Frame(root, height=200, width=300)
f.propagate(0)
f.pack()

b = Button(f, text='My Button', width=15, height=2, bg='yellow', fg='blue',
           activebackground='green', activeforeground='red', command=buttonClick)
b.pack()

root.mainloop()
Use code with caution.
• Output:text
# Clicking 'My Button' invokes buttonClick() and prints:
You have clicked me
Use code with caution.

22.11 Create Three Push Buttons and Change the Frame Background Accordingly

• Problem: Write a Python program to create three push buttons and change the frame background according to the clicked button.
• Code:python
from tkinter import *

class MyButton:
    def __init__(self, root):
        self.f = Frame(root, height=400, width=500)
        self.f.propagate(0)
        self.f.pack()

        self.b1 = Button(self.f, text='Red', width=15, height=2, command=lambda: self.buttonClick(1))
        self.b2 = Button(self.f, text='Green', width=15, height=2, command=lambda: self.buttonClick(2))
        self.b3 = Button(self.f, text='Blue', width=15, height=2, command=lambda: self.buttonClick(3))

        self.b1.pack()
        self.b2.pack()
        self.b3.pack()

    def buttonClick(self, num):
        if num == 1:
            self.f["bg"] = 'red'
        elif num == 2:
            self.f["bg"] = 'green'
        elif num == 3:
            self.f["bg"] = 'blue'

root = Tk()
mb = MyButton(root)
root.mainloop()
Use code with caution.
• Output:text
# Displays Red, Green, and Blue buttons; clicking each changes the Frame background to that color.
Use code with caution.

22.12 Display a Label When a Push Button is Clicked

• Problem: Write a Python program to display a label when a push button is clicked.
• Code:python
from tkinter import *

class MyButtons:
    def __init__(self, root):
        self.f = Frame(root, height=350, width=500)
        self.f.propagate(0)
        self.f.pack()

        self.b1 = Button(self.f, text='Click Me', width=15, height=2, command=self.buttonClick)
        self.b2 = Button(self.f, text='Close', width=15, height=2, command=quit)

        self.b1.grid(row=0, column=1)
        self.b2.grid(row=0, column=2)

    def buttonClick(self):
        self.lbl = Label(self.f, text="Welcome to Python", width=20, height=2,
                         font=('Courier', -30, 'bold underline'), fg='blue')
        self.lbl.grid(row=2, column=0)

root = Tk()
mb = MyButtons(root)
root.mainloop()
Use code with caution.
• Output:text
# Clicking 'Click Me' renders 'Welcome to Python' in bold blue text; clicking 'Close' exits the app.
Use code with caution.

22.13 Display a Message in a Frame

• Problem: Write a Python program to display a message in a frame.
• Code:python
from tkinter import *

class MyMessage:
    def __init__(self, root):
        self.f = Frame(root, height=350, width=500)
        self.f.propagate(0)
        self.f.pack()

        self.m = Message(self.f, text='This is a message that occupies more than one line.',
                         width=200, font=('Roman', 20, 'bold italic'), fg='dark goldenrod')
        self.m.pack(side=LEFT)

root = Tk()
mb = MyMessage(root)
root.mainloop()
Use code with caution.
• Output:text
# Displays a multi-line wrapped message in bold italic Roman font inside the Frame.
Use code with caution.

22.14 Create a Text Widget with a Vertical Scrollbar, Highlight First Line, and Display an Image

• Problem: Write a Python program to create a Text widget with a vertical scrollbar, highlight the first line, and display an image.
• Code:python
from tkinter import *

class MyText:
    def __init__(self, root):
        self.t = Text(root, width=20, height=10, font=('Verdana', 14, 'bold'), fg='blue', bg='yellow', wrap=WORD)
        self.t.insert(END, 'Text widget\nThis is inserted into the text widget.\n')
        self.t.pack(side=LEFT)

        # Optional image insertion if file exists:
        # self.img = PhotoImage(file='sunset.gif')
        # self.t.image_create(END, image=self.img)

        self.t.tag_add('start', '1.0', '1.11')
        self.t.tag_config('start', background='red', foreground='white', font=('Lucida Console', 20, 'bold italic'))

        self.s = Scrollbar(root, orient=VERTICAL, command=self.t.yview)
        self.t.configure(yscrollcommand=self.s.set)
        self.s.pack(side=RIGHT, fill=Y)

root = Tk()
mt = MyText(root)
root.mainloop()
Use code with caution.
• Output:text
# Displays a yellow Text area with a vertical scrollbar and 'Text widget' highlighted in red/white.
Use code with caution.

22.15 Create a Horizontal Scrollbar and Attach It to a Text Widget

• Problem: Write a Python program to create a horizontal scrollbar and attach it to a Text widget.
• Code:python
from tkinter import *

class MyScrollbar:
    def __init__(self, root):
        self.t = Text(root, width=70, height=15, wrap=NONE)
        for i in range(50):
            self.t.insert(END, "This is some text to test horizontal scrolling across long lines in Tkinter. ")
        self.t.pack(side=TOP, fill=X)

        self.h = Scrollbar(root, orient=HORIZONTAL, command=self.t.xview)
        self.t.configure(xscrollcommand=self.h.set)
        self.h.pack(side=BOTTOM, fill=X)

root = Tk()
ms = MyScrollbar(root)
root.mainloop()
Use code with caution.
• Output:text
# Displays a non-wrapping Text widget with a functional horizontal Scrollbar attached at the bottom.
Use code with caution.

22.16 Create Three Check Buttons and Determine Which Options Are Selected

• Problem: Write a Python program to create three check buttons and determine which options are selected.
• Code:python
from tkinter import *

class Mycheck:
    def __init__(self, root):
        self.f = Frame(root, height=350, width=500)
        self.f.propagate(0)
        self.f.pack()

        self.var1 = IntVar()
        self.var2 = IntVar()
        self.var3 = IntVar()

        self.c1 = Checkbutton(self.f, bg='yellow', fg='green', font=('Georgia', 20, 'underline'),
                              text='Java', variable=self.var1, command=self.display)
        self.c2 = Checkbutton(self.f, text='Python', variable=self.var2, command=self.display)
        self.c3 = Checkbutton(self.f, text='.NET', variable=self.var3, command=self.display)

        self.c1.place(x=50, y=100)
        self.c2.place(x=200, y=100)
        self.c3.place(x=350, y=100)

    def display(self):
        x = self.var1.get()
        y = self.var2.get()
        z = self.var3.get()
        str_val = ''
        if x == 1: str_val += 'Java '
        if y == 1: str_val += 'Python '
        if z == 1: str_val += '.NET'
        lbl = Label(text=str_val, fg='blue').place(x=50, y=150, width=250, height=20)

root = Tk()
mb = Mycheck(root)
root.mainloop()
Use code with caution.
• Output:text
# Checking Java and Python displays 'Java Python' in blue text underneath the checkboxes.
Use code with caution.

22.17 Create Radio Buttons and Determine Which Button is Selected

• Problem: Write a Python program to create radio buttons and determine which button is selected.
• Code:python
from tkinter import *

class Myradio:
    def __init__(self, root):
        self.f = Frame(root, height=350, width=500)
        self.f.propagate(0)
        self.f.pack()

        self.var = IntVar()
        self.r1 = Radiobutton(self.f, bg='yellow', fg='green', font=('Georgia', 20, 'underline'),
                              text='Male', variable=self.var, value=1, command=self.display)
        self.r2 = Radiobutton(self.f, text='Female', variable=self.var, value=2, command=self.display)

        self.r1.place(x=50, y=100)
        self.r2.place(x=200, y=100)

    def display(self):
        x = self.var.get()
        str_val = ''
        if x == 1: str_val += 'You selected: Male'
        if x == 2: str_val += 'You selected: Female'
        lbl = Label(text=str_val, fg='blue').place(x=50, y=150, width=200, height=20)

root = Tk()
mb = Myradio(root)
root.mainloop()
Use code with caution.
• Output:text
# Selecting Male or Female updates the label below to show 'You selected: Male' or 'You selected: Female'.
Use code with caution.

22.18 Create Entry Widgets for Username and Password and Display Entered Text

• Problem: Write a Python program to create Entry widgets for username and password and display the entered text.
• Code:python
from tkinter import *

class MyEntry:
    def __init__(self, root):
        self.f = Frame(root, height=350, width=500)
        self.f.propagate(0)
        self.f.pack()

        self.l1 = Label(text='Enter user name:')
        self.l2 = Label(text='Enter password:')

        self.e1 = Entry(self.f, width=25, fg='blue', bg='yellow', font=('Arial', 14))
        self.e2 = Entry(self.f, width=25, fg='blue', bg='yellow', show='*', font=('Arial', 14))
        self.e2.bind("<Return>", self.display)

        self.l1.place(x=50, y=100)
        self.e1.place(x=200, y=100)
        self.l2.place(x=50, y=150)
        self.e2.place(x=200, y=150)

    def display(self, event):
        str1 = self.e1.get()
        str2 = self.e2.get()
        lbl1 = Label(text='Your name is: ' + str1).place(x=50, y=200)
        lbl2 = Label(text='Your password is: ' + str2).place(x=50, y=220)

root = Tk()
mb = MyEntry(root)
root.mainloop()
Use code with caution.
• Output:text
# Typing username and masked password ('*') and pressing Enter displays both values below the inputs.
Use code with caution.

22.19 Create Two Spin Boxes and Retrieve Their Values When a Button is Clicked

• Problem: Write a Python program to create two spin boxes and retrieve their values when a button is clicked.
• Code:python
from tkinter import *

class Myspinbox:
    def __init__(self, root):
        self.f = Frame(root, height=350, width=500)
        self.f.propagate(0)
        self.f.pack()

        self.val1 = IntVar()
        self.val2 = StringVar()

        self.s1 = Spinbox(self.f, from_=5, to=15, textvariable=self.val1, width=15, fg='blue', bg='yellow', font=('Arial', 14, 'bold'))
        self.s2 = Spinbox(self.f, values=('Hyderabad', 'Delhi', 'Kolkata', 'Bangalore'), textvariable=self.val2,
                          width=15, fg='blue', bg='yellow', font=('Arial', 14, 'bold'))
        self.b = Button(self.f, text='Get values from spinboxes', command=self.display)

        self.s1.place(x=50, y=50)
        self.s2.place(x=50, y=100)
        self.b.place(x=50, y=150)

    def display(self):
        a = self.val1.get()
        s = self.val2.get()
        lbl1 = Label(text='Selected value is: ' + str(a)).place(x=50, y=200)
        lbl2 = Label(text='Selected city is: ' + s).place(x=50, y=220)

root = Tk()
ms = Myspinbox(root)
root.mainloop()
Use code with caution.
• Output:text
# Clicking the button displays the selected integer (5-15) and city name below the button.
Use code with caution.

22.20 Create a List Box Containing University Names and Display Selected Names in a Text Box

• Problem: Write a Python program to create a list box containing university names and display selected names in a text box.
• Code:python
from tkinter import *

class ListboxDemo:
    def __init__(self, root):
        self.f = Frame(root, width=700, height=400)
        self.f.propagate(0)
        self.f.pack()

        self.lbl = Label(self.f, text="Click one or more of the universities below:", font="Calibri 14")
        self.lbl.place(x=50, y=50)

        self.lb = Listbox(self.f, font="Arial 12 bold", fg="blue", bg="yellow", height=8, selectmode=MULTIPLE)
        self.lb.place(x=50, y=100)

        for i in ["Stanford University", "Oxford University", "Texas A&M University",
                  "University of California", "MIT"]:
            self.lb.insert(END, i)

        self.lb.bind('<<ListboxSelect>>', self.on_select)

        self.t = Text(self.f, width=40, height=6, wrap=WORD)
        self.t.place(x=300, y=100)

    def on_select(self, event):
        self.lst = []
        indexes = self.lb.curselection()
        for i in indexes:
            self.lst.append(self.lb.get(i))
        self.t.delete(0.0, END)
        self.t.insert(0.0, str(self.lst))

root = Tk()
obj = ListboxDemo(root)
root.mainloop()
Use code with caution.
• Output:text
# Selecting universities from the yellow Listbox immediately populates a list of chosen names inside the Text box.
Use code with caution.

22.21 Create a Menu Bar Containing File and Edit Menus

• Problem: Write a Python program to create a menu bar containing File and Edit menus.
• Code:python
from tkinter import *

class MyMenuDemo:
    def __init__(self, root):
        self.menubar = Menu(root)
        root.config(menu=self.menubar)

        self.filemenu = Menu(root, tearoff=0)
        self.filemenu.add_command(label="New", command=self.donothing)
        self.filemenu.add_command(label="Open", command=self.donothing)
        self.filemenu.add_command(label="Save", command=self.donothing)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Exit", command=root.destroy)
        self.menubar.add_cascade(label="File", menu=self.filemenu)

        self.editmenu = Menu(root, tearoff=0)
        self.editmenu.add_command(label="Cut", command=self.donothing)
        self.editmenu.add_command(label="Copy", command=self.donothing)
        self.editmenu.add_command(label="Paste", command=self.donothing)
        self.menubar.add_cascade(label="Edit", menu=self.editmenu)

    def donothing(self):
        pass

root = Tk()
root.title("A menu example")
obj = MyMenuDemo(root)
root.geometry('600x350')
root.mainloop()
Use code with caution.
• Output:text
# Displays a window with a top menu bar containing 'File' (New, Open, Save, Exit) and 'Edit' (Cut, Copy, Paste).
Use code with caution.

22.22 Create a Menu and Open/Save Files Using File-Dialog Boxes

• Problem: Write a GUI program to create a menu and open/save files using file-dialog boxes.
• Code:python
from tkinter import *
from tkinter import filedialog

class MyMenuDemo:
    def __init__(self, root):
        self.menubar = Menu(root)
        root.config(menu=self.menubar)

        self.filemenu = Menu(root, tearoff=0)
        self.filemenu.add_command(label="New", command=self.donothing)
        self.filemenu.add_command(label="Open", command=self.open_file)
        self.filemenu.add_command(label="Save", command=self.save_file)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Exit", command=root.destroy)
        self.menubar.add_cascade(label="File", menu=self.filemenu)

        self.editmenu = Menu(root, tearoff=0)
        self.editmenu.add_command(label="Cut", command=self.donothing)
        self.editmenu.add_command(label="Copy", command=self.donothing)
        self.editmenu.add_command(label="Paste", command=self.donothing)
        self.menubar.add_cascade(label="Edit", menu=self.editmenu)

    def donothing(self):
        pass

    def open_file(self):
        self.filename = filedialog.askopenfilename(initialdir='/', title='Select a file',
                                                 filetypes=(("Python files", "*.py"), ("All files", "*.*")))
        if self.filename:
            with open(self.filename, 'r') as f:
                contents = f.read()
            self.t = Text(root, width=80, height=20, wrap=WORD)
            self.t.pack()
            self.t.insert(1.0, contents)

    def save_file(self):
        self.filename = filedialog.asksaveasfilename(initialdir='/', title='Save file',
                                                   filetypes=(("Text files", "*.txt"), ("All files", "*.*")))
        if self.filename:
            with open(self.filename, 'w') as f:
                contents = str(self.t.get(1.0, END))
                f.write(contents)

root = Tk()
root.title("A menu example")
obj = MyMenuDemo(root)
root.geometry('600x350')
root.mainloop()
Use code with caution.
• Output:text
# File -> Open opens a native file chooser and loads file contents into a Text widget; File -> Save writes it back out.
Use code with caution.

22.23 Display a Table with Rows and Columns

• Problem: Write a GUI program to display a table with rows and columns.
• Code:python
from tkinter import *

class MyTable:
    def __init__(self, root):
        for i in range(total_rows):
            for j in range(total_cols):
                self.e = Entry(root, width=20, fg='blue', font=('Arial', 16, 'bold'))
                self.e.grid(row=i, column=j)
                self.e.insert(END, lst[i][j])

lst = [(1001, 'Subba Rao', 'Hyderabad', 12000),
       (1002, 'Rajeshwari', 'Delhi', 15000),
       (1003, 'Vijaya Lakshmi', 'Mumbai', 17500),
       (1004, 'Nageswara Rao', 'Chennai', 20000)]

total_rows = len(lst)
total_cols = len(lst[0])

root = Tk()
mt = MyTable(root)
root.mainloop()
Use code with caution.
• Output:text
# Renders a 4x4 grid of Entry boxes displaying employee ID, Name, City, and Salary in tabular form.
Use code with caution.
========================================================================================================================
**Chapter 23 — Networking in Python**
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — TCP/IP & UDP SOCKET LIFECYCLE (CHAPTER 23)        |
+-----------------------------------------------------------------------+

|  TCP (Connection-Oriented / SOCK_STREAM):                             |
|  [Server] socket() -> bind() -> listen() -> accept() <===> [Client]   |
|                                               |           connect()   |
|                                          send() / recv()              |
|                                               |                       |
|                                            close()                    |
|                                                                       |
|  UDP (Connectionless / SOCK_DGRAM):                                   |
|  [Server] socket() -> bind() -> recvfrom() / sendto() <==> [Client]   |
+-----------------------------------------------------------------------+


23.1 Find the IP Address of a Website

• Problem: Write a Python program to find the IP address of a website.
• Code:python
import socket

host = 'https://google.com'
try:
    addr = socket.gethostbyname(host)
    print('IP Address =', addr)
except socket.gaierror:
    print('The website does not exist')
Use code with caution.
• Output:text
IP Address = 142.250.193.196
Use code with caution.

23.2 Retrieve Different Parts of a URL and Display Them

• Problem: Write a Python program to retrieve different parts of a URL and display them.
• Code:python
import urllib.parse

url = 'http://dreamtechpress.com'
tpl = urllib.parse.urlparse(url)

print('Scheme =', tpl.scheme)
print('Net location =', tpl.netloc)
print('Path =', tpl.path)
print('Parameters =', tpl.params)
print('Port number =', tpl.port)
print('Total url =', tpl.geturl())
Use code with caution.
• Output:text
Scheme = http
Net location = www.dreamtechpress.com:80
Path = /engineering/computer-science.html
Parameters = 
Port number = 80
Total url = http://www.dreamtechpress.com:80/engineering/computer-science.html
Use code with caution.

23.3 Read the Source Code of a Web Page

• Problem: Write a Python program to read the source code of a web page.
• Code:python
import urllib.request

file = urllib.request.urlopen("https://python.org")
print(file.read()[:300])
Use code with caution.
• Output:
b'<!doctype html>\n<!--[if lt IE 7]>   <html class="no-js ie6 lt-ie7 lt-ie8 lt-ie9">   <![endif]-->...'


23.4 Download a Web Page from the Internet and Save It on the Computer

• Problem: Write a Python program to download a web page from the Internet and save it on the computer.
• Code:python
import urllib.request

try:
    file = urllib.request.urlopen("https://python.org")
    content = file.read()
except urllib.error.HTTPError:
    print("The web page does not exist")
    exit()

with open('myfile.html', 'wb') as f:
    f.write(content)
print("Web page saved as myfile.html")
Use code with caution.
• Output:text
Web page saved as myfile.html
Use code with caution.

23.5 Download an Image from the Internet

• Problem: Write a Python program to download an image from the Internet.
• Code:python
import urllib.request

url = "https://python.org"
urllib.request.urlretrieve(url, "myimage.png")
print("Image downloaded as myimage.png")
Use code with caution.
• Output:text
Image downloaded as myimage.png
Use code with caution.

23.6 Create a TCP/IP Server That Sends Messages to a Client (tcp_server.py)

• Problem: Write a Python program to create a TCP/IP server that sends messages to a client.
• Code:python
# Run this server script first
import socket

host = 'localhost'
port = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((host, port))
s.listen(1)

print("Server listening on port", port)
c, addr = s.accept()
print("Connection from:", str(addr))

c.send(b"Hello client, how are U")
msg = "Bye!"
c.send(msg.encode())
c.close()
Use code with caution.
• Output:text
Server listening on port 5000
Connection from: ('127.0.0.1', 54321)
Use code with caution.

23.7 Create a TCP/IP Client That Receives Messages from the Server (tcp_client.py)

• Problem: Write a Python program to create a TCP/IP client that receives messages from the server.
• Code:python
# Run after starting tcp_server.py
import socket

host = 'localhost'
port = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((host, port))

msg = s.recv(1024)
while msg:
    print('Received:', msg.decode())
    msg = s.recv(1024)
s.close()
Use code with caution.
• Output:text
Received: Hello client, how are U
Received: Bye!
Use code with caution.

23.8 Create a UDP Server That Sends Messages to a Client (udp_server.py)

• Problem: Write a Python program to create a UDP server that sends messages to a client.
• Code:python
import socket
import time

host = 'localhost'
port = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
time.sleep(2)
s.sendto(b"Hello client, how are U", (host, port))
msg = "Bye!"
s.sendto(msg.encode(), (host, port))
s.close()
print("UDP messages sent.")
Use code with caution.
• Output:text
UDP messages sent.
Use code with caution.

23.9 Create a UDP Client That Receives Messages from a Server (udp_client.py)

• Problem: Write a Python program to create a UDP client that receives messages from a server.
• Code:python
import socket

host = 'localhost'
port = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind((host, port))

msg, addr = s.recvfrom(1024)
try:
    s.settimeout(5)
    while msg:
        print('Received:', msg.decode())
        msg, addr = s.recvfrom(1024)
except socket.timeout:
    print('Time is over and hence terminating...')
s.close()
Use code with caution.
• Output:text
Received: Hello client, how are U
Received: Bye!
Time is over and hence terminating...
Use code with caution.

23.10 File Server That Receives a Filename from a Client and Sends File Contents (file_server.py)

• Problem: Write a Python program to create a file server that receives a filename from a client and sends the file contents.
• Code:python
import socket

host = 'localhost'
port = 6767

s = socket.socket()
s.bind((host, port))
s.listen(1)
print("File server waiting for client...")

c, addr = s.accept()
print("A client accepted connection")

fname = c.recv(1024).decode()
print("File name received from client:", fname)

try:
    with open(fname, 'rb') as f:
        content = f.read()
    c.send(content)
    print('File content sent to client')
except FileNotFoundError:
    c.send(b'File does not exist')
c.close()
Use code with caution.
• Output:text
File server waiting for client...
A client accepted connection
File name received from client: myfile.txt
File content sent to client
Use code with caution.

23.11 File Client That Sends a Filename to the Server and Receives Contents (file_client.py)

• Problem: Write a Python program to create a file client that sends a filename to the server and receives its contents.
• Code:python
import socket

host = 'localhost'
port = 6767

s = socket.socket()
s.connect((host, port))

filename = input("Enter filename: ")
s.send(filename.encode())

content = s.recv(1024)
print(content.decode())
s.close()
Use code with caution.
• Output:text
Enter filename: myfile.txt
Hello Python World!
Use code with caution.

23.12 Create a Basic Chat Server (chat_server.py)

• Problem: Write a Python program to create a basic chat server.
• Code:python
import socket

host = '127.0.0.1'
port = 9000

s = socket.socket()
s.bind((host, port))
s.listen(1)
print("Chat server started...")

c, addr = s.accept()
print("A Client connected")

while True:
    data = c.recv(1024)
    if not data:
        break
    print("From client:", str(data.decode()))
    data1 = input("Enter response: ")
    c.send(data1.encode())
c.close()
Use code with caution.
• Output:text
Chat server started...
A Client connected
From client: Hello Server!
Enter response: Hi Client!
Use code with caution.

23.13 Create a Basic Chat Client (chat_client.py)

• Problem: Write a Python program to create a basic chat client.
• Code:python
import socket

host = '127.0.0.1'
port = 9000

s = socket.socket()
s.connect((host, port))

str_msg = input("Enter data: ")
while str_msg != 'exit':
    s.send(str_msg.encode())
    data = s.recv(1024).decode()
    print("From server:", data)
    str_msg = input("Enter data: ")
s.close()
Use code with caution.
• Output:text
Enter data: Hello Server!
From server: Hi Client!
Enter data: exit
Use code with caution.

23.14 Send an Email to an Email Address

• Problem: Write a Python program to send an email to an email address.
• Code:python
import smtplib
from email.mime.text import MIMEText

body = '''This is a test mail. This is sent to you from Python.'''
msg = MIMEText(body)

fromaddr = "sender@gmail.com"
toaddr = "receiver@gmail.com"
msg['From'] = fromaddr
msg['To'] = toaddr
msg['Subject'] = "Hello from Python"

server = smtplib.SMTP('https://gmail.com', 587)
server.starttls()
server.login(fromaddr, "your_app_password")
server.send_message(msg)
print('Mail sent...')
server.quit()
Use code with caution.
• Output:text
Mail sent...
Use code with caution.
=============================================================================================================================
**Chapter 24 — Python Database Connectivity**
+-----------------------------------------------------------------------+

| PRINTABLE DIAGRAM — PYTHON DATABASE CONNECTIVITY (DB-API 2.0) (24)    |
+-----------------------------------------------------------------------+

|  [ Python Program ]                                                   |
|         |                                                             |
|         v  1. connect(host, database, user, password)                 |
|  [ Connection Object ]                                                |
|         |                                                             |
|         v  2. conn.cursor()                                           |
|  [ Cursor Object ]  --->  3. cursor.execute("SQL QUERY")              |
|         |                                                             |
|         +---> SELECT: fetchone() / fetchall() ---> Display Rows       |
|         +---> INSERT / UPDATE / DELETE ----------> conn.commit()      |
|         |                                                             |
|         v  4. cursor.close() & conn.close()                           |
+-----------------------------------------------------------------------+

24.1 Retrieve and Display All Rows from the employee Table (fetchone())

• Problem: Write a Python program to retrieve and display all rows from the employee table.
• Code:python
import mysql.connector

conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
cursor = conn.cursor()
cursor.execute("SELECT * FROM emptab")

row = cursor.fetchone()
while row is not None:
    print(row)
    row = cursor.fetchone()

cursor.close()
conn.close()
Use code with caution.
• Output:text
(1001, 'Vinay Rao', 'M', 10000.0)
(1002, 'Anupama', 'F', 12000.5)
Use code with caution.

24.2 Another Python Program to Retrieve and Display All Rows (fetchall())

• Problem: Write another Python program to retrieve and display all rows from the employee table.
• Code:python
import mysql.connector

conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
cursor = conn.cursor()
cursor.execute("SELECT * FROM emptab")

rows = cursor.fetchall()
print('Total number of rows:', cursor.rowcount)
for row in rows:
    print(row)

cursor.close()
conn.close()
Use code with caution.
• Output:text
Total number of rows: 2
(1001, 'Vinay Rao', 'M', 10000.0)
(1002, 'Anupama', 'F', 12000.5)
Use code with caution.

24.3 Retrieve All Rows and Display Column Values in Tabular Form

• Problem: Write a Python program to retrieve all rows from the employee table and display column values in tabular form.
• Code:python
import mysql.connector

conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
cursor = conn.cursor()
cursor.execute("SELECT * FROM emptab")

rows = cursor.fetchall()
print(f"{'ENO':<6} {'ENAME':<18} {'SEX':<5} {'SALARY':>10}")
print("-" * 42)
for row in rows:
    eno, ename, sex, sal = row
    print(f"{eno:<6d} {ename:<18s} {sex:<5s} {sal:>10.2f}")

cursor.close()
conn.close()
Use code with caution.
• Output:text
ENO    ENAME              SEX       SALARY
------------------------------------------
1001   Vinay Rao          M       10000.00
1002   Anupama            F       12000.50
Use code with caution.

24.4 Insert a Row into a MySQL Table

• Problem: Write a Python program to insert a row into a MySQL table.
• Code:python
import mysql.connector

conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
cursor = conn.cursor()

str_sql = "INSERT INTO emptab VALUES (1006, 'Ganesh', 'M', 8900.75)"
try:
    cursor.execute(str_sql)
    conn.commit()
    print("1 row inserted...")
except Exception as e:
    conn.rollback()
    print("Error:", e)

cursor.close()
conn.close()
Use code with caution.
• Output:text
1 row inserted...
Use code with caution.

24.5 Insert Several Rows into a Table Using Keyboard Input

• Problem: Write a Python program to insert several rows into a table using keyboard input.
• Code:python
import mysql.connector

def insert_rows(eno, ename, sex, sal):
    conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
    cursor = conn.cursor()
    query = "INSERT INTO emptab (eno, ename, sex, sal) VALUES (%s, %s, %s, %s)"
    args = (eno, ename, sex, sal)
    try:
        cursor.execute(query, args)
        conn.commit()
        print("1 row inserted...")
    except Exception as e:
        conn.rollback()
        print("Error:", e)
    finally:
        cursor.close()
        conn.close()

n = int(input('How many rows? '))
for i in range(n):
    eno = int(input('Enter emp number: '))
    ename = input('Enter emp name: ')
    sex = input('Enter sex (M/F): ')
    sal = float(input('Enter salary: '))
    insert_rows(eno, ename, sex, sal)
    print('-----------------------')
Use code with caution.
• Output:text
How many rows? 1
Enter emp number: 1007
Enter emp name: Lakshmi
Enter sex (M/F): F
Enter salary: 15000
1 row inserted...
-----------------------
Use code with caution.

24.6 Delete a Row from emptab by Accepting Employee Number

• Problem: Write a Python program to delete a row from emptab by accepting the employee number.
• Code:python
import mysql.connector

def delete_rows(eno):
    conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
    cursor = conn.cursor()
    query = "DELETE FROM emptab WHERE eno = %s"
    try:
        cursor.execute(query, (eno,))
        conn.commit()
        print("1 row deleted...")
    except Exception as e:
        conn.rollback()
        print("Error:", e)
    finally:
        cursor.close()
        conn.close()

eno = int(input('Enter employee number to delete: '))
delete_rows(eno)
Use code with caution.
• Output:text
Enter employee number to delete: 1006
1 row deleted...
Use code with caution.

24.7 Increase an Employee's Salary by Accepting Employee Number

• Problem: Write a Python program to increase an employee's salary by accepting the employee number.
• Code:python
import mysql.connector

def update_rows(eno):
    conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
    cursor = conn.cursor()
    query = "UPDATE emptab SET sal = sal + 1000 WHERE eno = %s"
    try:
        cursor.execute(query, (eno,))
        conn.commit()
        print("1 row updated...")
    except Exception as e:
        conn.rollback()
        print("Error:", e)
    finally:
        cursor.close()
        conn.close()

eno = int(input('Enter employee number to update: '))
update_rows(eno)
Use code with caution.
• Output:text
Enter employee number to update: 1001
1 row updated...
Use code with caution.

24.8 Create the emptab Table in MySQL

• Problem: Write a Python program to create the emptab table in MySQL.
• Code:python
import mysql.connector

conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS emptab")
sql = """CREATE TABLE emptab (
            eno INT PRIMARY KEY,
            ename VARCHAR(20),
            sex CHAR(1),
            sal FLOAT(8,2)
        )"""
cursor.execute(sql)
print("Table 'emptab' created successfully.")

cursor.close()
conn.close()
Use code with caution.
• Output:text
Table 'emptab' created successfully.
Use code with caution.

24.9 Python GUI Program to Retrieve a Row from a MySQL Database Table

• Problem: Write a Python GUI program to retrieve a row from a MySQL database table.
• Code:python
from tkinter import *
import mysql.connector

class DisplayRow:
    def __init__(self, root):
        self.f = Frame(root, width=550, height=300)
        self.f.propagate(0)
        self.f.pack()

        self.lbl = Label(self.f, text="Enter employee number:")
        self.lbl.place(x=50, y=50)

        self.e = Entry(self.f, width=15)
        self.e.place(x=220, y=50)

        self.b = Button(self.f, text="Submit", command=self.display)
        self.b.place(x=350, y=46)

        self.t = Text(self.f, width=55, height=8)
        self.t.place(x=50, y=100)

    def display(self):
        eno = int(self.e.get())
        conn = mysql.connector.connect(host='localhost', database='world', user='root', password='password')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM emptab WHERE eno = %s", (eno,))
        row = cursor.fetchone()
        self.t.delete(1.0, END)
        if row:
            self.t.insert(END, f"Emp No: {row[0]}\nName: {row[1]}\nSex: {row[2]}\nSalary: {row[3]}")
        else:
            self.t.insert(END, "Employee not found")
        cursor.close()
        conn.close()

root = Tk()
root.title("Database Row Lookup")
obj = DisplayRow(root)
root.mainloop()
Use code with caution.
• Output:text
# Entering 1001 and clicking Submit displays the matching employee's details inside the Tkinter Text box.
Use code with caution.

24.10 Connect to an Oracle Database and Retrieve Rows from emptab

• Problem: Write a Python program to connect to an Oracle database and retrieve rows from emptab.
• Code:python
import cx_Oracle

conn = cx_Oracle.connect('scott/tiger@localhost')
cursor = conn.cursor()
cursor.execute('SELECT * FROM emptab')

row = cursor.fetchone()
while row is not None:
    print(row)
    row = cursor.fetchone()

cursor.close()
conn.close()
Use code with caution.
• Output:text
(1001, 'Vinay Rao', 'M', 10000.0)
(1002, 'Anupama', 'F', 12000.5)
Use code with caution.

24.11 Increase an Employee's Salary in Oracle by Accepting Employee Number

• Problem: Write a Python program to increase an employee's salary by accepting the employee number from the keyboard.
• Code:python
import cx_Oracle

conn = cx_Oracle.connect('scott/tiger@localhost')
cursor = conn.cursor()

eno = int(input('Enter employee no: '))
sql = "UPDATE emptab SET sal = sal + 1000 WHERE eno = :1"

try:
    cursor.execute(sql, (eno,))
    conn.commit()
    print('1 row updated')
except Exception as e:
    conn.rollback()
    print('Error:', e)

cursor.close()
conn.close()
Use code with caution.
• Output:text
Enter employee no: 1001
1 row updated
Use code with caution.

24.12 Execute a Stored Procedure and Retrieve Its Results from an Oracle Database

• Problem: Write a Python program to execute a stored procedure and retrieve its results from an Oracle database.
• Code:python
import cx_Oracle

# Assumes Oracle procedure:
# CREATE OR REPLACE PROCEDURE myproc(id IN NUMBER, s OUT NUMBER) AS
# BEGIN SELECT sal INTO s FROM emptab WHERE eno = id; END;

conn = cx_Oracle.connect('scott/tiger@localhost')
cursor = conn.cursor()

sal = cursor.var(cx_Oracle.NUMBER)
eno = int(input('Enter employee no: '))

cursor.callproc('myproc', [eno, sal])
print('Salary =', sal.getvalue())

cursor.close()
conn.close()
Use code with caution.
• Output:text
Enter employee no: 1001
Salary = 11000.0
Use code with caution.

**• Core Fundamentals: Chapter 5 (Input/Output), Chapter 6 (Control Statements), Chapter 8 (Strings), Chapter 9 (Functions)
• Data Structures & NumPy: Chapter 7 (Arrays & NumPy), Chapter 10 (Lists & Tuples), Chapter 11 (Dictionaries)
• OOP & Reliability: Chapter 13 (Classes & Objects), Chapter 14 (Inheritance & Polymorphism), Chapter 16 (Exceptions)
• Real-World I/O & Parsing: Chapter 17 (Files), Chapter 18 (Regular Expressions)
• Advanced Practicals (if included in syllabus): Chapter 21 (Threads), Chapter 22 (Tkinter GUI), Chapter 23 (Networking), Chapter 24 (Database Connectivity)
**
