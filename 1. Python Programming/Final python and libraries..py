
Python does not have a single fixed list of libraries; it consists of over 200 built-in modules in the Python Standard Library and hundreds of thousands of third-party packages hosted on the Python Package Index (PyPI)

Because listing every library is impossible, Python libraries are best understood by grouping them into the Built-in Standard Library and the most essential third-party libraries by domain.

Library is a group of modules that contain functions, classes and methods to perform common tasks like data manipulation, math operations, web scraping and more. Python libraries make coding faster, cleaner and more efficient
by providing ready-to-use solutions for different domains such as data science, web development, machine learning and automation.

popular external python libraries : numpy ,tensorflow, pandas ,Scipy,matplotlib,pytorch,scikit-learn

Working of Python Library
Importing a library gives access to pre-written code stored in separate modules. In simple terms instead of writing the logic for a task, you import the library that already has it.

For example, most Python libraries consist of .py source files. Some libraries may also include compiled extension files such as .pyd or .dll on Windows and .so files on Linux/macOS for improved performance.
Example: Here Python's built-in random library is imported and used its randint() function to generate a random number between 1 and 10.


Example: Here Python's built-in random library is imported and used its randint() function to generate a random number between 1 and 10.

import random
print(random.randint(1, 10))

Types of Python Library
Python libraries are divided into two main types:

1. Built-in Python Standard Library
It is a collection of modules that come bundled with every Python installation, we don’t need to install anything separately. Most of these modules are written in C for better performance.

Examples of built-in modules:

math: Mathematical operations
os: Interact with the operating system
datetime: Date and time operations
random: Generate random numbers
json: Handles JSON data encoding and decoding.
2. External Python Libraries
External (third-party) libraries are not included with Python by default. You can install them easily using the pip package manager. Popular External Python Libraries:

NumPy: A library for numerical computing that provides support for arrays, matrices, and mathematical operations.
Pandas: A library for data analysis and manipulation using powerful data structures like DataFrame and Series.
Matplotlib: It is a data visualization library that helps you create a wide variety of static, animated and interactive plots. It supports charts such as bar graphs, line charts, histograms and scatter plots.
SciPy: A library for advanced scientific and mathematical computations built on top of NumPy.
TensorFlow: It is an open-source machine learning and deep learning framework developed by Google. It allows developers to build and train neural networks for tasks such as image recognition, natural language processing and predictive modeling.
Scikit-learn: It is a popular machine learning library built on top of NumPy and SciPy. It offers simple and efficient tools for classification, regression, clustering and dimensionality reduction.
Scrapy: A library for web scraping and extracting structured data from websites.
PyTorch: A deep learning framework with GPU support for building and training neural networks.
PyGame: It is a cross-platform library used for developing 2D games and multimedia applications. It provides modules for handling graphics, sound and user input with ease.
Keras: A high-level deep learning library that provides an easy interface for building neural networks.
Using Libraries in Python Programs
To use any library, it first needs to be imported into your Python program using the import statement. Once imported, you can directly call the functions or methods defined inside that library. You can import libraries in three main ways:

Import the entire library: import library_name for example, import math
Import a specific function or class: from library_name import function_name for example, from math import sqrt
Import a library with an alias: import library_name as alias for example, import pandas as pd
Example 1: This program imports the entire math library and uses one of its functions.

import math
A = 16
print(math.sqrt(A))

Explanation:

math library is imported and math.sqrt() is used to calculate the square root of 16.
Since the full library is imported, we must prefix the function with the library name (math.).
Example 2: This program imports only selected functions from an external library to simplify usage.from numpy import array, mean
a = array([10, 20, 30, 40, 50])
print(mean(a))

array() and mean() functions are imported from the NumPy library.
array() is used to create a NumPy array from a list and mean() calculates the average value of all elements in the array.
As these functions are imported directly, we don’t need to use the numpy. prefix each time we call them

1.Python — Target syllabus
Python recall tracker
0/14
[ ] Variables, data types and type casting
[ ] Operators and input/output
[ ] Conditional statements
[ ] Loops and pattern problems
[ ] Functions, scope and lambda
[ ] Strings and slicing
[ ] Lists and tuples
[ ] Dictionaries and sets
[ ] Comprehensions
[ ] Object-oriented programming
[ ] Exception handling
[ ] File handling and JSON
[ ] Modules and packages
[ ] Independent mini-project

Your primary resource remains Apna College Prime AI/ML, sections 4–8, supplemented with independent coding exercises as required.
2. DSA — Target syllabus
DSA recall tracker
0/18
[ ] Time and space complexity
[ ] Arrays
[ ] Strings
[ ] Hashing
[ ] Sorting algorithms
[ ] Linear and binary search
[ ] Two pointers
[ ] Sliding window
[ ] Prefix sums
[ ] Recursion
[ ] Linked lists
[ ] Stacks and queues
[ ] Binary trees and BST
[ ] Heaps
[ ] Graphs — BFS and DFS
[ ] Backtracking
[ ] Greedy algorithms
[ ] Dynamic programming

Mark topics complete only after demonstrating independent understanding.

Write a Python program to find the second-largest distinct element in a list without using sort() or sorted().

  use two variables (first and second) and update them as you loop through the list once.
  nums = [10, 20, 4, 45, 99, 99]
code:
first = second = None

for n in nums:
    if first is None or n > first:
        second = first
        first = n
    elif n != first and (second is None or n > second):
        second = n

print(second)  # 45



  What you should do for every topic:

  Review
Understand relevance and prerequisites.
[ ] Recall
Write down what you already know without references.
[ ] Study
Learn only the necessary concepts and knowledge gaps.
[ ] Implement
Reproduce examples without looking at the solution.
[ ] Practise
Solve exercises independently.
[ ] Debug
Identify errors and test edge cases.
[ ] Apply
Understand practical and interview applications.
[ ] Explain
Teach the concept aloud in your own words.
[ ] Assessment
Pass the independent competency test.
[ ] Document
Save code, mistakes and original revision notes.
Reset for next topic

Concept	Software engineering	DSA	AI/ML
Variables	Managing application state	Counters, pointers, indices	Model parameters
Data types	Representing and validating data	Choosing data structures	Features, labels and datasets
Operators	Business logic and calculations	Comparisons and algorithms	Loss functions and mathematical operations
Mutability	Preventing unintended changes	In-place algorithms	Data transformations
Type conversion	Processing user input	Handling problem inputs	Data preprocessing
Memory and references	Debugging and object management	Space complexity	Efficient data handling
Boolean logic	Authentication and validation	Algorithmic conditions	Filtering and classification
Prerequisites: Basic arithmetic, logical thinking and access to a Python interpreter. No advanced programming knowledge is required.

Master learning tracker
0/66

Module 1 — Variables and identifiers0/15 completed[ ] What is a variable?
[ ] Variable declaration and initialization
[ ] Identifiers and naming rules
[ ] Keywords and reserved words
[ ] Naming conventions — snake_case, PascalCase, UPPER_CASE
[ ] Assignment and reassignment
[ ] Multiple and chained assignment
[ ] Swapping variables
[ ] Dynamic typing and strong typing
[ ] Objects, references and memory
[ ] id(), type() and isinstance()
[ ] Constants in Python
[ ] Deleting variables using del
[ ] Variable annotations
[ ] Common variable-related errors
Module 2 — Data types0/22 completed[ ] Classification of Python data types
[ ] Integer — int
[ ] Floating-point — float
[ ] Complex numbers — complex
[ ] Boolean — bool
[ ] Strings — str
[ ] Lists — list
[ ] Tuples — tuple
[ ] Range — range
[ ] Sets — set
[ ] Frozen sets — frozenset
[ ] Dictionaries — dict
[ ] None and NoneType
[ ] bytes, bytearray and memoryview
[ ] Mutable and immutable objects
[ ] Hashable and unhashable objects
[ ] Type checking
[ ] Implicit type conversion
[ ] Explicit type conversion
[ ] Truthiness and falsiness
[ ] Integer precision and floating-point limitations
[ ] Shallow copy and deep copy
Module 3 — Operators0/19 completed[ ] Arithmetic operators
[ ] Comparison and relational operators
[ ] Assignment operators
[ ] Augmented assignment operators
[ ] Logical operators
[ ] Short-circuit evaluation
[ ] Bitwise operators
[ ] Binary number representation
[ ] Left shift and right shift
[ ] Membership operators
[ ] Identity operators
[ ] Equality vs identity — == and is
[ ] Operator precedence
[ ] Operator associativity
[ ] Chained comparisons
[ ] Conditional expressions
[ ] Assignment expressions — walrus operator
[ ] Operators with different data types
[ ] Introduction to operator overloading
Module 4 — Practical integration0/10 completed[ ] Input and output
[ ] Input validation and type conversion
[ ] Mathematical expressions
[ ] Real-world calculation programs
[ ] Output prediction exercises
[ ] Debugging and edge cases
[ ] DSA problem-solving applications
[ ] AI/ML applications
[ ] Interview question bank
[ ] Final competency assessment

Module 1 — Variables and Identifiers
Lesson 1.1 — What is a variable?
1. Intuition
Imagine you want to store a student's name, age and marks in a Python program.

Instead of repeatedly writing the actual values, you give them meaningful names.
student_name = "Adhi"age = 21marks = 85.5


Here:
- student_name refers to "Adhi".
- age refers to 21.
- marks refers to 85.5.
These names allow us to access and use the corresponding objects later.
print(student_name)print(age)print(marks)


Output:
Adhi
21
85.5


2. Technical definition
A variable in Python is a name that is bound to an object.

A common beginner explanation is that a variable is a container that stores data. That analogy is useful initially, but Python's reference-based model is more accurate.
age = 21

3. Syntax of a variable
variable_name = expression


For example:
salary = 25000name = "Krishna"height = 175.5is_employed = False


The = symbol is called the assignment operator.

Python evaluates the right-hand expression and binds the left-hand name to the resulting object.
result = 10 + 20


x = 10x = 20x = 30print(x)


Output:
30


The name x first refers to 10, then 20, and finally 30.

6. Variables referencing other variables' objects
Consider:
a = 10b = aa = 50print(a)print(b)


Output:
50
10


Why?

When we execute b = a, Python binds b to the object that a currently refers to. It does not create a permanent connection between the two names.

7. Dynamic typing
Python is a dynamically typed language.
x = 100print(type(x))x = "Hello"print(type(x))x = 3.14print(type(x))


Output:
<class 'int'>
<class 'str'>
<class 'float'>


Python allows the same name to refer to objects of different types during execution.

Technically, the objects have types; the variable name does not have a permanently fixed runtime type.

However, just because Python allows you to change the kind of object a variable refers to does not mean that doing so is always good programming practice.
salary = 25000salary = "Microsoft"


This is syntactically valid but semantically confusing.

Professional code should use meaningful and consistent variable names.
8. Strong typing
Python is also commonly described as strongly typed.

Consider:
a = 10b = "20"print(a + b)


Python raises a TypeError because addition between an integer and a string is not defined in this way.

You must perform an appropriate conversion.
print(a + int(b))


Output:
30


Dynamic typing	Strong typing
Types are determined and checked during execution as needed	Incompatible operations are not arbitrarily permitted
Names can refer to objects of different types	Appropriate conversions are required for incompatible types
"x = 10 followed by x = ""Hi"" is valid"	"10 + ""Hi"" raises an error"
Dynamic typing does not mean Python has no data types.
9. Assignment vs equality
This distinction is fundamental.
Symbol	Meaning	Example
=	Assignment	x = 10
==	Equality comparison	x == 10
x = 10print(x == 10)print(x == 20)


Output:
True
False


The assignment operator binds a name to an object. The equality operator checks whether values are considered equal.

We will explore this further in the operators module.
5. Practical applications
DSA — Managing algorithm state
numbers = [10, 20, 30, 40]count = 0total = 0for number in numbers:    count = count + 1    total = total + numberprint(count)print(total)


Output:
4
100


Here, variables allow an algorithm to maintain information as it processes elements.

Time complexity: \(O(n)\)

Auxiliary space complexity: \(O(1)\), under the usual fixed-size numeric value assumption.
Software engineering — Application state
username = "adhi"
failed_attempts = 0
is_authenticated = False
maximum_attempts = 3

Such variables can represent user information, authentication status and application configuration.
Machine learning — Model configuration
learning_rate = 0.01
epochs = 100
batch_size = 32
model_name = "Linear Regression"

These variables represent configuration values that may control model training or identify a model.

We will learn their exact ML significance later.

sum = 100

print(sum([10, 20, 30]))

  7. Notebook-ready revision notes
Topic: Python Variables
- A variable is a name bound to an object.
- Assignment evaluates the right-hand expression and binds the left-hand name.
- Python does not require an explicit type declaration before assignment.
- Python is dynamically and strongly typed.
- Objects have types, identities and values.
- Reassignment changes a name's binding.
- Multiple names can refer to the same object.
- type() returns the type of an object.
- Using an undefined name raises NameError.
- Incompatible operations can raise TypeError.
- = performs assignment, whereas == performs equality comparison.
- Meaningful names improve code readability and maintainability.
Key interview sentence: Python variables are names bound to objects rather than containers with permanently declared types.


  8. Independent practice
Do not use AI-generated solutions. Attempt these exercises yourself.

  No.	Exercise
1	Create variables for your name, age, college, branch and graduation year. Print them.
2	Store your marks in three subjects and calculate their total and average.
3	Create variables for a rectangle's length and breadth. Calculate its area and perimeter.
4	Assign an integer, string, float and Boolean to four variables. Print their types.
5	Assign three different types of objects to the same variable sequentially. Print its type after each assignment.

1. Personal & College Details

python
name = "Arun"
age = 20
college = "ABC Engineering College"
branch = "Computer Science"
graduation_year = 2027

print("Name:", name)
print("Age:", age)
print("College:", college)
print("Branch:", branch)
print("Graduation Year:", graduation_year)


2. Total and Average Marks

python
sub1 = 85
sub2 = 90
sub3 = 80

total = sub1 + sub2 + sub3
average = total / 3

print("Total Marks:", total)
print("Average Marks:", average)
  
  
3. Rectangle Area and Perimeter

python
length = 10
breadth = 5

area = length * breadth
perimeter = 2 * (length + breadth)

print("Area:", area)
print("Perimeter:", perimeter)
  
4. Data Types of Four Variables

python
num_int = 25
text_str = "Python"
num_float = 9.5
flag_bool = True

print(type(num_int))
print(type(text_str))
print(type(num_float))
print(type(flag_bool))

  
5. Dynamic Typing (Reassigning the Same Variable)

python
x = 100
print(type(x))

x = "Hello"
print(type(x))

x = 3.14
print(type(x))


 No.	Exercise
6	Swap the values of two variables using a third variable.
7	Swap two variables without using a third named variable.
8	Convert a temperature from Celsius to Fahrenheit.
9	Calculate the final product price after a percentage discount and GST.
10	Convert a given number of seconds into hours, minutes and seconds.
  
6. Swap Two Variables (Using a Third Variable)

python
a = 10
b = 20

temp = a
a = b
b = temp

print("a =", a)
print("b =", b)

  
7. Swap Two Variables (Without a Third Variable)

python
a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)

  
8. Celsius to Fahrenheit Conversion

python
celsius = 37
fahrenheit = (celsius * 9/5) + 32

print("Temperature in Fahrenheit:", fahrenheit)


9. Final Product Price After Discount and GST

python
price = 1000
discount_percent = 10
gst_percent = 18

discounted_price = price - (price * discount_percent / 100)
final_price = discounted_price + (discounted_price * gst_percent / 100)

print("Final Price:", final_price)


 
10. Convert Seconds into Hours, Minutes, and Seconds

python
total_seconds = 3665

hours = total_seconds // 3600
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60
seconds = remaining_seconds % 60

print(f"{hours} hours, {minutes} minutes, {seconds} seconds")


 No.	Exercise
11	Calculate the simple interest and final amount on a loan.
12	Calculate the monthly savings of a person from income and expenses.
13	Calculate the Euclidean distance between two points.
14	Calculate a simple linear regression prediction using \(y=mx+c\).
15	Calculate the squared error between an actual value and a predicted value.
 
11. Simple Interest and Final Amount

python
principal = 10000
rate = 5       # annual interest rate in %
time = 2       # time in years

simple_interest = (principal * rate * time) / 100
final_amount = principal + simple_interest

print("Simple Interest:", simple_interest)
print("Final Amount:", final_amount)
            
12. Monthly Savings

python
income = 50000
expenses = 32000

savings = income - expenses

print("Monthly Savings:", savings)

  
13. Euclidean Distance Between Two Points

python
import math

x1, y1 = 2, 3
x2, y2 = 6, 6

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print("Euclidean Distance:", distance)


14. Simple Linear Regression Prediction (\(y = mx + c\))

python
m = 2.5   # slope
x = 4     # input feature
c = 1.0   # y-intercept

y = m * x + c

print("Predicted value (y):", y)  

  
15. Squared Error

python
actual = 15
predicted = 12

squared_error = (actual - predicted) ** 2

print("Squared Error:", squared_error)


  
Question 1

Code:
python
x = 10
y = x
x = 30
print(x, y)

  output :30 10 


  
Question 2

Code:
python
a = 5
b = a + 5
a = 20
print(a, b)

  output: 20 10


 
Question 3

Code:
python
x = 10
x = "Python"
print(type(x))
Output:
 <class 'str'>

  
Question 4

Code:
python
a = "10"
b = 20
print(a + b)
Output :TypeError: can only concatenate str (not "int") to str

  
Question 5

Code:
python
a = 10
A = 20
print(a, A)
Output :
 10 20

 
Question 6

Code:
python
x = x + 1
print(x)
Output:
text
NameError: name 'x' is not defined


  
1. What a Python Variable Actually Is

Unlike languages such as C or Java where a variable is a fixed "box" in memory that holds a value, a Python variable is simply a name (or label) attached to an object in memory.
• When you create a variable, Python creates an object (like the integer 10) somewhere in memory and sticks a label (x) onto it.
• You can verify this using the built-in id() function, which shows the unique memory address of the object a name points to.

2. Assignment and Reassignment

• Assignment (x = 10): Creates an object (10) in memory and binds the name x to it.
• Reassignment (x = 20): Does not overwrite 10 inside a box. Instead, Python creates a new object (20), detaches the label x from 10, and sticks it onto 20.
• Shared References (y = x): Attaches a second label (y) to the exact same object that x points to. If x is later reassigned to 30, y still points to the original object (10).

3. Dynamic Typing vs. Strong Typing

Python is both dynamically typed and strongly typed—two concepts that describe different behaviors:

Feature	What It Means	Example
Dynamic Typing	Variable names do not have fixed types; types belong to the objects, not the names. A name can be reassigned to objects of completely different types at runtime.	x = 10 (points to an int)
x = "Hi" (now points to a str)
Strong Typing	Python strictly enforces object types during operations and will not automatically convert incompatible types to prevent errors.	"10" + 5 raises a TypeError instead of guessing whether to return "105" or 15.


4. Relationship Between Names and Objects

• Objects live in memory and hold three things: a type (e.g., int), a value (e.g., 10), and a reference count (how many names point to it).
• Names live in a namespace (like a dictionary mapping names to object references) and have no type of their own.
• Multiple names, one object: Multiple variables can point to the same object (a = 10; b = a).
• Garbage Collection: When an object's reference count drops to zero (no names point to it anymore), Python automatically deletes it from memory.

5. = vs. ==

• = (Assignment Operator): Binds a name on the left to the result of the expression on the right.python
score = 100   # Assigns the object 100 to the name 'score'

== (Equality Comparison Operator): Checks whether the values of two objects are equal and evaluates to a Boolean (True or False).python
score == 100  # Evaluates to True
score == 50   # Evaluates to False

6.    Write a Basic Calculation Program
     
# Input values
base_salary = 40000
bonus_percentage = 15
tax_deduction = 5000

# Calculations
bonus_amount = (base_salary * bonus_percentage) / 100
gross_salary = base_salary + bonus_amount
net_salary = gross_salary - tax_deduction

# Output
print("Base Salary:", base_salary)
print("Bonus Amount:", bonus_amount)
print("Gross Salary:", gross_salary)
print("Net Salary:", net_salary)

    Output:
    Base Salary: 40000
Bonus Amount: 6000.0
Gross Salary: 46000.0
Net Salary: 41000.0



  What is an identifier?
An identifier is a name used to identify a variable, function, class, module or another named entity in Python.
student_name = "Adhi"age = 21


Here, student_name and age are identifiers.
Classification of identifiers
Python Identifiers
│
├── Variable names
│   └── student_name
│
├── Function names
│   └── calculate_total
│
├── Class names
│   └── Student
│
├── Module names
│   └── mathematics
│
└── Constant names
    └── MAX_LIMIT


3. Rules for naming identifiers
For ordinary ASCII identifiers, Python allows:
- Uppercase letters: A-Z
- Lowercase letters: a-z
- Digits: 0-9
- Underscore: _
An identifier cannot start with a digit, contain spaces or ordinary special symbols, or be a reserved keyword.

Python also supports certain Unicode characters, but English identifiers are preferable for our professional coding practice.
Identifier
    │
    ├── First character
    │   ├── Letter
    │   └── Underscore
    │
    └── Remaining characters
        ├── Letters
        ├── Digits
        └── Underscores

Restrictions:
    - No spaces
    - No reserved keywords
    - No ordinary special symbols
    - Case-sensitive


Valid and invalid identifiers
Identifier	Valid?	Reason
name	Yes	Letters
_name	Yes	Underscore permitted
student1	Yes	Digit after a letter
first_name	Yes	Underscore permitted
MAX_VALUE	Yes	Uppercase permitted
1student	No	Starts with a digit
first name	No	Contains a space
student-name	No	Contains a hyphen
price@	No	Contains a special symbol
class	No	Reserved keyword
4. Case sensitivity
Python is a case-sensitive programming language.
name = "Adhi"Name = "Krishna"NAME = "Arjuna"print(name)print(Name)print(NAME)


Output:
Adhi
Krishna
Arjuna


Reference diagram
Variable names                Objects

name  --------------------->  "Adhi"

Name  --------------------->  "Krishna"

NAME  --------------------->  "Arjuna"


All three identifiers are different.
5. Keywords in Python
Keywords are reserved words that have predefined grammatical meanings in Python.

They cannot be used as ordinary identifiers.

For example:
if = 10


Output:
SyntaxError: invalid syntax


Python's traditional reserved keywords
False       None        True
and         as          assert
async       await       break
class       continue    def
del         elif        else
except      finally     for
from        global      if
import      in          is
lambda      nonlocal    not
or          pass        raise
return      try         while
with        yield


Rather than memorizing the number of keywords, retrieve the exact list supported by your installed Python version.
import keywordprint(keyword.kwlist)print(len(keyword.kwlist))


To check whether a word is a keyword:
import keywordprint(keyword.iskeyword("if"))print(keyword.iskeyword("student"))


Output:
True
False


6. Soft keywords
Soft keywords have special meaning only in specific grammatical contexts.

Examples in Python 3.12 and later include:
match
case
_
type


Unlike reserved keywords, they can be used as identifiers outside their special contexts.
match = 100case = 200print(match)print(case)


Output:
100
200


You can inspect your installed Python version's soft keywords using:
import keywordprint(keyword.softkwlist)


7. Professional naming conventions
Python developers generally follow PEP 8, the Python style guide.
Convention	Usage	Example
snake_case	Variables and functions	student_name
PascalCase	Classes	StudentDetails
UPPER_CASE	Constants	MAX_ATTEMPTS
lowercase	Short module names	math
_leading_underscore	Non-public members by convention	_balance
camelCase	Not preferred for ordinary Python variables	studentName
Python Naming Conventions
│
├── Variables
│   └── student_marks
│
├── Functions
│   └── calculate_average()
│
├── Classes
│   └── StudentDetails
│
├── Constants
│   └── MAX_MARKS
│
└── Modules
    └── student_utils.py


Bad vs good naming
# Poor naminga = 25000b = 5000c = a - b


# Meaningful namingmonthly_salary = 25000monthly_expenses = 5000monthly_savings = monthly_salary - monthly_expenses


Both programs perform the same calculation, but the second is much easier to understand and maintain.
Constants
PI = 3.14159MAX_ATTEMPTS = 3MINIMUM_AGE = 18


Python does not enforce constants merely because their names are uppercase. Uppercase naming communicates that a value is intended to remain unchanged.
8. Keywords vs built-in names
This distinction is important for interviews.
Reserved keywords	Built-in names
Part of Python grammar	Predefined objects or functions
Cannot be ordinary identifiers	Can be reassigned, but generally should not be
if, for, while	print, sum, list, int
Example of built-in name shadowing:
list = 100numbers = list((1, 2, 3))


Output:
TypeError: 'int' object is not callable


Internal working
Before assignment:

list -------> Built-in list class


After list = 100:

Current namespace
│
└── list ---> Integer object: 100

Built-in namespace
│
└── list ---> Built-in list class


When list() is called:
    │
    ├── Python finds the name in the current namespace
    ├── The name refers to integer 100
    └── TypeError


Avoid using these built-in names as ordinary variables:
list        tuple       dict        set
str         int         float       bool
sum         max         min         len
print       input       type        id
range       sorted      open        abs


9. Validating identifiers
Python provides the isidentifier() string method.
print("student_name".isidentifier())print("1student".isidentifier())print("class".isidentifier())


Output:
True
False
True


Notice that "class".isidentifier() returns True because it has the correct identifier structure. However, class is a reserved keyword.

Therefore, complete validation requires checking both conditions.
import keywordname = "student_name"is_valid = name.isidentifier() and not keyword.iskeyword(name)print(is_valid)


Output:
True


Check identifier
       │
       ▼
 Is its structure valid?
       │
   ┌───┴───┐
   No      Yes
   │        │
Invalid     ▼
       Is it a keyword?
            │
        ┌───┴───┐
       Yes      No
        │        │
     Invalid    Valid


10. Independent exercises
Exercise 1 — Identify valid and invalid names
Determine whether each identifier is valid and explain why.
1.  student_age
2.  2marks
3.  _salary
4.  first-name
5.  True
6.  total_marks
7.  StudentName
8.  student name
9.  __value
10. class
11. marks2
12. match
13. print
14. None
15. total$


Exercise 2 — Improve variable names
Rewrite the following program using professional naming conventions.
a = 50000b = 10000c = 5000d = a - b - cprint(d)


Exercise 3 — Independent implementation
Write a Python program that accepts an identifier from the user and determines whether it is a valid ordinary Python identifier.

Test cases:
Input: student_name
Output: Valid identifier

Input: 123name
Output: Invalid identifier

Input: for
Output: Invalid identifier


  Here are concise, interview-ready answers to all 10 Python questions.

1. What is an identifier in Python?

An identifier is the name given to entities like variables, functions, classes, modules, or other objects so you can reference them in your code.

2. What are the rules for naming identifiers?

• Can contain letters (a–z, A–Z), digits (0–9), and underscores (_).
• Must start with a letter or an underscore (cannot start with a digit).
• Cannot contain spaces or special characters (@, $, %, -, etc.).
• Cannot be a reserved keyword (like if, for, class).

3. Is Python case-sensitive?

Yes. Python treats uppercase and lowercase letters as completely different characters, meaning total, Total, and TOTAL are three distinct identifiers.

4. What is the difference between a keyword and a built-in function?

• Keyword: A reserved word with special syntactic meaning built directly into Python's grammar (e.g., if, while, def, return). You cannot use keywords as variable names.
• Built-in Function: A pre-written function available in Python's default namespace (builtins) to perform common tasks (e.g., print(), len(), type()). Unlike keywords, built-in function names are valid identifiers.

5. What are soft keywords?

Introduced in Python 3.10, soft keywords (such as match, case, type, and _) act as keywords only in specific syntactic contexts (like structural pattern matching or type aliases) but can still be used as normal variable or function names elsewhere without causing a SyntaxError.

6. Can we use print as a variable name?

Yes, technically, because print is a built-in function rather than a reserved keyword. However, doing so (print = 10) overwrites the reference in your current scope and breaks the ability to call print() afterward, so it should always be avoided.

7. Does Python enforce constants?

No. Python has no mechanism to prevent a variable's value from being reassigned. By convention (PEP 8), developers write constants in ALL_CAPS_WITH_UNDERSCORES (e.g., MAX_CONNECTIONS = 100) to signal to other programmers that the value should not be modified.

8. What is the difference between snake_case and PascalCase?

• snake_case: All lowercase words separated by underscores (e.g., user_name, calculate_total). Used in Python (per PEP 8) for variables, functions, and module names.
• PascalCase (CapWords): Every word starts with a capital letter with no underscores (e.g., BankAccount, StudentRecord). Used in Python for class names.

9. Why does "class".isidentifier() return True?

The string method .isidentifier() only checks whether a string follows Python's lexical naming syntax (starts with a letter/underscore and contains valid characters). It does not check whether the word is a reserved keyword. To check if a string is a keyword, you must also check keyword.iskeyword("class") from the keyword module.

10. What is built-in name shadowing?

Built-in name shadowing happens when you create a local or global variable with the same name as a Python built-in function or type (e.g., list = [1, 2, 3] or sum = 50). Because Python searches local and global scopes before the built-in scope (LEGB rule), your variable hides ("shadows") the built-in function, causing a TypeError if you later try to call it as a function.


  Single assignment
Assigning an object to a single variable name is called single assignment.
Syntax
variable = expression


Example
age = 21
  salary = 25000
        name = "Adhi"


Internal working
Statement: age = 21

        Evaluate RHS
             |
             v
      Integer object (21)
             ^
             |
          Bind name
             |
            age


The right-hand side (RHS) is evaluated before the assignment is performed.
x = 10x = x + 5print(x)


Output:
15


Execution flow
Step 1: x = 10

x -------> 10

Step 2: Evaluate x + 5

10 + 5 = 15

Step 3: Rebind x

x -------> 15


The integer object 10 is not modified. The name x is rebound to an integer object representing 15.
3. Multiple assignment
Python allows us to assign multiple values to multiple variables in a single statement.
Syntax
variable1, variable2, variable3 = value1, value2, value3


Example
name, age, salary = "Adhi", 21, 25000print(name)print(age)print(salary)


Output:
Adhi
21
25000


Internal working
Right-hand side:

("Adhi", 21, 25000)
    |     |     |
    v     v     v
  name   age  salary


Conceptually, the values on the right are packed together and then unpacked into the corresponding targets.
Important rule
Without starred unpacking, the number of values must match the number of assignment targets.
a, b, c = 10, 20


Error:
ValueError: not enough values to unpack


Similarly:
a, b = 10, 20, 30


Error:
ValueError: too many values to unpack


4. Chained assignment
Chained assignment binds multiple names to the same object.
Syntax
a = b = c = value


Example
a = b = c = 100

print(a)
print(b)
print(c)

Output:
100
100
100


Object reference diagram
a ---------+
           |
b ---------+-------> Integer object (100)
           |
c ---------+


The right-hand expression is evaluated once, and each target is assigned the resulting object.
What happens during reassignment?
a = b = c = 100

b = 500

print(a, b, c)


Output:

  100 500 100


  Before reassignment:

a ---------+
           |
b ---------+-------> 100
           |
c ---------+


After b = 500:

a ---------+
           +-------> 100
c ---------+

b -----------------> 500


Reassigning one name does not automatically reassign the others.
Important distinction
Multiple assignment	Chained assignment
a, b = 10, 20	a = b = 10
Assigns corresponding values	Assigns the same object
Uses unpacking	Evaluates one RHS expression
Values can be different	All names initially refer to the same object
5. Sequential vs multiple assignment
Consider these two programs.
Sequential assignment
a = 10b = 20a = bb = aprint(a, b)


Output:
20 20


Dry run
Statement	a	b
a = 10	10	—
b = 20	10	20
a = b	20	20
b = a	20	20
The original value of a is lost from these bindings before the second assignment happens.
Multiple assignment
a = 10b = 20a, b = b, aprint(a, b)


Output:
20 10


Why does this work? Python evaluates the entire right-hand side before assigning the values to the targets.
6. Swapping variables
Swapping means exchanging the values associated with two variables.
Method 1 — Using a temporary variable
a = 10b = 20temp = aa = bb = tempprint(a, b)


Output:
20 10


Dry run
Initial state:

a = 10
b = 20

Step 1: temp = a

a = 10
b = 20
temp = 10

Step 2: a = b

a = 20
b = 20
temp = 10

Step 3: b = temp

a = 20
b = 10
temp = 10


Method 2 — Python unpacking
a = 10b = 20a, b = b, aprint(a, b)


Output:
20 10


Internal working
Initial state:

a -------> 10
b -------> 20


Statement: a, b = b, a

Step 1: Evaluate RHS

(b, a) ---> (20, 10)

Step 2: Assign corresponding values

a -------> 20
b -------> 10


  7. Iterable unpacking
Unpacking means extracting individual elements from an iterable and assigning them to separate targets.
List unpacking
numbers = [10, 20, 30]a, b, c = numbersprint(a, b, c)


Output:
10 20 30


Tuple unpacking
student = ("Adhi", 21, 85)name, age, marks = studentprint(name, age, marks)


String unpacking
a, b, c = "AI!"print(a)print(b)print(c)


Output:
A
I
!


Range unpacking
a, b, c = range(1, 4)print(a, b, c)


Output:
1 2 3


Classification
Iterable Unpacking
|
+-- List
|   +-- [10, 20, 30]
|
+-- Tuple
|   +-- (10, 20, 30)
|
+-- String
|   +-- "ABC"
|
+-- Range
|   +-- range(3)
|
+-- Other iterables
    +-- Dictionaries (keys by default)
    +-- Sets
    +-- Generators


Avoid relying on a particular unpacking order for sets because sets do not guarantee a particular iteration order.
8. Extended unpacking — Star operator
Python allows a starred assignment target to collect remaining elements into a list.
Syntax
first, *remaining = iterable


Example 1 — Remaining elements
numbers = [10, 20, 30, 40, 50]first, *remaining = numbersprint(first)print(remaining)


Output:
10
[20, 30, 40, 50]


Example 2 — Last element
*remaining, last = numbersprint(remaining)print(last)


Output:
[10, 20, 30, 40]
50


Example 3 — Middle elements
first, *middle, last = numbersprint(first)print(middle)print(last)


Output:
10
[20, 30, 40]
50


Text diagram
Input: [10, 20, 30, 40, 50]

        10   20   30   40   50
         |    |    |    |    |
         |    +----+----+    |
         |         |         |
         v         v         v
       first     middle     last
         |         |         |
        10    [20,30,40]    50


Important rules
- The starred target collects elements into a list.
- Only one starred target is allowed at each unpacking level.
- The starred target can collect zero elements.
- Enough elements must exist for the non-starred targets.
a, *b, c = [10, 20]print(a, b, c)


Output:
10 [] 20


9. Nested unpacking
Nested unpacking extracts values from nested iterable structures.
student = ("Adhi", (85, 90, 95))name, (maths, python, dsa) = studentprint(name)print(maths)print(python)print(dsa)


Output:
Adhi
85
90
95


Structure
student
|
+-- "Adhi" ----------------> name
|
+-- (85, 90, 95)
    |
    +-- 85 ----------------> maths
    +-- 90 ----------------> python
    +-- 95 ----------------> dsa


The unpacking targets must match the corresponding nested structure.
10. Object references and aliasing
This is one of the most important concepts in Python.

When two or more names refer to the same object, they are aliases for that object.
a = [10, 20, 30]b = a


Memory representation
a ---------+
           |
           +-------> List object
           |         [10, 20, 30]
b ---------+


Now modify the list:
b.append(40)print(a)print(b)


Output:
[10, 20, 30, 40]
[10, 20, 30, 40]


After mutation
a ---------+
           |
           +-------> Same list object
           |         [10, 20, 30, 40]
b ---------+


Both names refer to the same list. Therefore, modifying that list through either name is observable through the other.
Dangerous chained assignment
a = b = c = []a.append(100)print(a)print(b)print(c)


Output:
[100]
[100]
[100]


If you want three independent lists, write:
a, b, c = [], [], []


Shared lists:

a ----+
b ----+-------> [100]
c ----+


Independent lists:

a ------------> []

b ------------> []

c ------------> []


We will explore mutability, shallow copies and deep copies in the data types module.
11. Time and space complexity
Under the usual assumptions used in DSA:
Operation	Time	Auxiliary space
Simple name assignment	O(1)	O(1)
Swapping two references	O(1)	O(1)
Unpacking n elements	O(n)	Depends on implementation and targets
Starred unpacking of n elements	O(n)	O(n) worst case
Assigning an existing list to another name	O(1)	O(1)
Shallow copying a list of n elements	O(n)	O(n)
Assignment of an existing object does not automatically copy all its contents.

The cost of evaluating the right-hand expression must be considered separately.
12. Practical applications
DSA — Swapping array elements
Swapping is frequently used in sorting algorithms.
numbers = [30, 10, 20]numbers[0], numbers[1] = numbers[1], numbers[0]print(numbers)


Output:
[10, 30, 20]


DSA — Updating algorithm state
a, b = 0, 1a, b = b, a + b


This assignment technique is useful when generating Fibonacci numbers.
Software engineering — Multiple return values
def calculate(a, b):    return a + b, a - btotal, difference = calculate(20, 10)print(total)print(difference)


Output:
30
10


AI/ML — Dataset dimensions
A common NumPy operation is:
rows, columns = dataset.shape


For a two-dimensional dataset with shape (1000, 5):
dataset.shape = (1000, 5)
                   |   |
                   v   v
                 rows columns


This allows us to determine the dimensions of a dataset.
 
13. Common mistakes and debugging
Mistake	Consequence
a, b = 10, 20, 30	ValueError
a, b = 10	TypeError
*a, *b = numbers	SyntaxError
Sequential swapping without preserving the original value	Incorrect result
a = b = [] when independent lists are required	Unintended shared state
Assuming assignment creates a copy	Aliasing bugs

 
Relying on set iteration order	Unreliable assumptions about element positions
14. GitHub-ready revision notes
PYTHON ASSIGNMENT AND UNPACKING
================================

1. Single Assignment
   a = 10

2. Multiple Assignment
   a, b = 10, 20

3. Chained Assignment
   a = b = c = 10

4. Swapping
   a, b = b, a

5. Iterable Unpacking
   a, b, c = [10, 20, 30]

6. Extended Unpacking
   first, *remaining = numbers

7. Nested Unpacking
   a, (b, c) = (1, (2, 3))

8. Aliasing
   a = [1, 2, 3]
   b = a

KEY PRINCIPLES
--------------------------------
- RHS expressions are evaluated before
  assignment to the targets.

- Assignment binds names to objects.

- Assignment does not automatically
  create a copy of an object.

- Multiple names can refer to the
  same object.

- Starred unpacking collects remaining
  elements into a list.

- Python unpacking is the preferred
  technique for swapping variables.


15. Independent coding exercises
Solutions are intentionally withheld.

  
Beginner


1. Assign five values to five variables in a single statement

python
a, b, c, d, e = 10, 20, 30, 40, 50
print(a, b, c, d, e)  # 10 20 30 40 50
Use code with caution.

2. Swap two numbers using a temporary variable

python
x, y = 5, 10
temp = x
x = y
y = temp
print(x, y)  # 10 5
Use code with caution.

3. Swap two numbers using unpacking

python
x, y = 5, 10
x, y = y, x
print(x, y)  # 10 5
Use code with caution.

4. Unpack a string containing four characters

python
word = "CODE"
c1, c2, c3, c4 = word
print(c1, c2, c3, c4)  # C O D E
Use code with caution.

5. Extract the first and last elements of a list using unpacking

python
nums = [10, 20, 30, 40, 50]
first, *_, last = nums
print("First:", first, "Last:", last)  # First: 10 Last: 50
Use code with caution.

Intermediate


6. Rotate three variable values from (a, b, c) to (c, a, b)

python
a, b, c = 1, 2, 3
a, b, c = c, a, b
print(a, b, c)  # 3 1 2
Use code with caution.

7. Extract first, middle, and last elements using starred unpacking

python
nums = [10, 20, 30, 40, 50]
first, *middle, last = nums
print("First:", first)    # First: 10
print("Middle:", middle)  # Middle: [20, 30, 40]
print("Last:", last)      # Last: 50
Use code with caution.

8. Unpack a nested student record containing name, age, and three marks

python
student = ("Rahul", 20, (88, 92, 85))
name, age, (m1, m2, m3) = student
print(f"Name: {name}, Age: {age}, Marks: {m1}, {m2}, {m3}")
Use code with caution.

9. Create three independent lists and show modifying one doesn't affect others

python
list1, list2, list3 = [], [], []
list1.append(100)

print("List 1:", list1)  # [100]
print("List 2:", list2)  # []
print("List 3:", list3)  # []
Use code with caution.

Applied & Advanced


10. Swap the first and last elements of a list without a named variable

python
items = [1, 2, 3, 4, 5]
items[0], items[-1] = items[-1], items[0]
print(items)  # [5, 2, 3, 4, 1]
Use code with caution.

11. Generate the first ten Fibonacci numbers using multiple assignment

python
a, b = 0, 1
for _ in range(10):
    print(a, end=" ")
    a, b = b, a + b
# Output: 0 1 1 2 3 5 8 13 21 34
Use code with caution.

12. Rotate a non-empty list by one position to the right using unpacking

python
nums = [10, 20, 30, 40, 50]
*rest, last = nums
rotated = [last, *rest]
print(rotated)  # [50, 10, 20, 30, 40]
Use code with caution

  
Question 1

Question: Predict the output.
python
a = b = 10
b = 20
print(a, b)
Use code with caution.
Answer: 10 20 — Both a and b initially reference 10. Reassigning b = 20 points b to a new int object without affecting a.

Question 2

Question: Predict the output.
python
a, b = 5, 10
a, b = b, a + b
print(a, b)
Use code with caution.
Answer: 10 15 — Python evaluates the full right-hand side (10, 5 + 10) before assigning to a and b.

Question 3

Question: Predict the output.
python
a, *b, c = [1, 2, 3, 4, 5]
print(a, b, c)
Use code with caution.
Answer: 1 [2, 3, 4] 5 — a gets 1, c gets 5, and *b collects the middle elements into a list.

Question 4

Question: Predict the output.
python
a = b = [1, 2]
b.append(3)
print(a, b)
Use code with caution.
Answer: [1, 2, 3] [1, 2, 3] — Chained assignment binds both names to the same list object, so b.append(3) mutates the list seen by both a and b.

Question 5

Question: Predict the output.
python
a, b = [], []
a.append(10)
print(a, b)
Use code with caution.
Answer: [10] [] — Two separate empty list objects are created and unpacked, so appending to a does not change b.

Question 6

Question: Identify the error.
python
a, b = 100
Use code with caution.
Answer: TypeError: cannot unpack non-iterable int object — An int cannot be unpacked into multiple variables.

Question 7

Question: Predict the output.
python
a, *b = [10]
print(a, b)
Use code with caution.
Answer: 10 [] — a gets 10, and *b captures the remaining zero items as an empty list.

Question 8

Question: Predict the output.
python
a, b, c = 1, 2, 3
a, b, c = c, a, b
print(a, b, c)
Use code with caution.
Answer: 3 1 2 — Simultaneous tuple evaluation rotates the values to (3, 1, 2).

Question 9

Question: Predict the output.
python
a, (b, c) = (10, (20, 30))
print(a, b, c)
Use code with caution.
Answer: 10 20 30 — Nested unpacking matches the inner tuple structure and assigns 10, 20, and 30.

Question 10

Question: Predict the output.
python
a = [1, 2]
b = a
b = [3, 4]
print(a, b)
Use code with caution.
Answer: [1, 2] [3, 4] — b = [3, 4] reassigns b to a new list instead of mutating [1, 2], so a stays [1, 2].

  
1. What is multiple assignment in Python?

Multiple assignment allows you to assign values to multiple variables in a single statement, either by unpacking an iterable (a, b = 10, 20) or by chaining assignments (a = b = 10).

2. What is chained assignment?

Chained assignment binds multiple variable names to the exact same object in a single line (e.g., x = y = z = 0). Python evaluates the expression on the right once and attaches all target names to that single resulting object.

3. How does Python swap two variables without a temporary named variable?

Using tuple packing and unpacking: a, b = b, a. Python first evaluates the right-hand side into a temporary tuple (b, a) in memory, then unpacks those values into a and b from left to right.

4. What is iterable unpacking?

Iterable unpacking splits the elements of an iterable (such as a list, tuple, string, or generator) into individual variables in one assignment (e.g., x, y, z =). By default, the number of variables must match the number of elements in the iterable.

5. What is extended unpacking?

Extended unpacking (introduced in PEP 3132) uses a single starred expression (*) on the left side of an assignment to capture zero or more remaining elements from an iterable when the exact length is unknown or only specific positions are needed (e.g., first, *rest =).

6. What type of object does a starred unpacking target receive?

A starred unpacking target always receives a list, regardless of the original iterable's type (even if you unpack a tuple, string, or set, and even if zero elements are matched, in which case it receives an empty list []).

7. What is aliasing?

Aliasing occurs when two or more variable names point to the exact same object in memory (e.g., b = a). Because both names reference the same underlying object (id(a) == id(b)), mutating the object through one name affects what you see through the other.

8. Does assignment create a copy of an object?

No. Assignment (=) never copies data; it only binds a name (reference) to an existing object in memory. To create a copy of a mutable object, you must explicitly use methods like .copy(), slicing ([:]), or the copy module.

9. Why can a = b = [] cause bugs?

Because a = b = [] creates only one empty list object and aliases both a and b to it. Any in-place modification made through one variable (like a.append(1)) unexpectedly alters the data accessed through the other variable (b also becomes ``).

10. What is the difference between reassignment and mutation?

• Reassignment (x =): Points the variable name x to a brand-new object in memory, leaving the original object unchanged for any other references.
• Mutation (x.append(4)): Modifies the internal contents of an existing mutable object in place without changing its memory address (id), affecting all variables aliased to that object.


  

  Python Objects, Identity, References & Memory Management: This lesson is particularly important because it explains how Python works behind the scenes. Understanding it will make learning lists, dictionaries, functions, OOP, linked lists and memory-efficient AI/ML applications much easier.
============================================================================================================================  
  Everything in Python is an object
Python represents its data using objects. Integers, strings, lists, functions and even classes are objects.

Every Python object has three fundamental properties:
Python Object
│
├── Identity
│   └── What uniquely identifies this object
│
├── Type
│   └── What kind of object it is
│
└── Value
    └── The data represented by the object


For example:
x = 100


Conceptual representation:
Variable name                 Python object

                         +--------------------+
x ---------------------> | Identity: unique   |
                         | Type: int          |
                         | Value: 100         |
                         +--------------------+


We can inspect these properties:
x = 100print(id(x))print(type(x))print(x)


Possible output:
140728345678912
<class 'int'>
100


The identity number shown here is illustrative. Your actual output may differ.
Property	Description	Access
Identity	Unique identity during the object's lifetime	id(x)
Type	Determines supported operations and behaviour	type(x)
Value	Data represented by the object	x
An object's identity and type do not change during its lifetime. Its value may change if it is mutable.
3. The id() function
The id() function returns an integer representing an object's identity.
Syntax
id(object)


Example
a = 100b = aprint(id(a))print(id(b))print(id(a) == id(b))


The first two identity values will be identical, and the final output will be:
True


Internal representation
a = 100
b = a

a ---------+
           |
           v
      +-----------+
      | int: 100  |
      | ID: A     |
      +-----------+
           ^
           |
b ---------+


Both names refer to the same object.
After reassignment
a = 100b = aa = 200print(id(a) == id(b))


Output:
False


Before reassignment:

a ----+
      +----> Object A: 100
b ----+


After a = 200:

a ---------> Object B: 200

b ---------> Object A: 100


Is id() a memory address?
In CPython, the standard and most widely used Python implementation, id() corresponds to the object's memory address.

However, Python's language specification guarantees object identity, not a particular physical memory address implementation.

Important rules:
- An identity remains constant throughout an object's lifetime.
- Two simultaneously existing distinct objects have different identities.
- An identity may be reused after the original object is destroyed.
- Do not write programs that depend on specific identity numbers.
4. The type() function
The type() function returns an object's type.
Syntax
type(object)


Example
a = 10b = 3.14c = "Python"d = Truee = [1, 2, 3]f = (1, 2, 3)g = {"name": "Adhi"}h = Noneprint(type(a))print(type(b))print(type(c))print(type(d))print(type(e))print(type(f))print(type(g))print(type(h))


Output:
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'list'>
<class 'tuple'>
<class 'dict'>
<class 'NoneType'>


Why does type matter?
An object's type determines which operations are supported.
print(10 + 20)print("AI" + "ML")print([1, 2] + [3, 4])


Output:
30
AIML
[1, 2, 3, 4]


The same + operator behaves differently depending on the operand types.
                 + Operator
                      |
       +--------------+--------------+
       |              |              |
       v              v              v
    Integers        Strings         Lists
       |              |              |
    Addition     Concatenation   Concatenation
       |              |              |
    10 + 20      "AI" + "ML"    [1] + [2]
       |              |              |
       30           "AIML"         [1, 2]


This concept will later connect to polymorphism and operator overloading.
5. The isinstance() function
The isinstance() function checks whether an object is an instance of a specified class or one of its subclasses.
Syntax
isinstance(object, class_or_type)


Example
age = 21print(isinstance(age, int))print(isinstance(age, str))print(isinstance(age, float))


Output:
True
False
False


Checking multiple types
value = 3.14print(isinstance(value, (int, float)))


Output:
True


Practical input validation
salary = 25000if isinstance(salary, (int, float)):    print("Numeric value")else:    print("Invalid value")


Difference between type() and isinstance()
type()	isinstance()
Returns the object's exact type	Returns True or False
Useful for inspecting objects	Useful for checking object types
Exact type comparison excludes subclasses	Supports inheritance
type(x) is int	isinstance(x, int)
Consider:
print(type(True) is int)print(isinstance(True, int))


Output:
False
True


Why?

Python's bool type is a subclass of int.
object
   |
   +-- int
        |
        +-- bool
             |
             +-- True
             +-- False


Consequently:
print(True + True)print(True + False)print(False + False)


Output:
2
1
0


We will study this behaviour in detail during Boolean data types.

Professional recommendation: Prefer isinstance() when checking compatibility with a type and its subclasses. Use exact type() comparisons when you specifically need to exclude subclasses.
6. Object references
A reference connects a name to an object.
a = [10, 20, 30]b = ac = b


a --------+
          |
b --------+-------> List object
          |         [10, 20, 30]
c --------+


There are three names, but only one list object in this example.
print(id(a) == id(b))print(id(b) == id(c))


Output:
True
True


Now:
b.append(40)print(a)print(b)print(c)


Output:
[10, 20, 30, 40]
[10, 20, 30, 40]
[10, 20, 30, 40]


Reference assignment vs copying
a = [10, 20, 30]b = ac = a.copy()


a --------+
          |
          +-------> Object A
b --------+         [10, 20, 30]


c ----------------> Object B
                    [10, 20, 30]


Although both list objects contain equal values, they are distinct objects.
a.append(40)print(b)print(c)


Output:
[10, 20, 30, 40]
[10, 20, 30]


This distinction is essential when manipulating datasets and implementing algorithms.
7. Identity vs equality
Python provides different operators for checking equality and identity.
Operator	Meaning
==	Checks equality
!=	Checks inequality
is	Checks whether two references identify the same object
is not	Checks whether two references identify different objects
Example
a = [1, 2, 3]b = [1, 2, 3]c = aprint(a == b)print(a is b)print(a is c)print(a == c)


Output:
True
False
True
True


Copyable reference diagram
a --------+
          +-------> Object A: [1, 2, 3]
c --------+


b ----------------> Object B: [1, 2, 3]


a == b  --> True   (Equal contents)
a is b  --> False  (Different objects)

a == c  --> True   (Equal contents)
a is c  --> True   (Same object)


Interactive demonstration
Separate listsShared referenceDifferent values

a = [1, 2, 3]
b = [1, 2, 3]

a
Object A[1, 2, 3]

b
Object B[1, 2, 3]


a == b

True

a is b

False


Professional use of is
Use is when checking against None.
result = Noneif result is None:    print("No result available")


Avoid using is to compare numeric or string values.
# Preferredif username == "Adhi":    print("Welcome")


Golden rule: Use == for value comparison and is for object identity.
8. Mutable and immutable objects
Mutable objects
Mutable objects can be modified after their creation without changing their identity.

Examples:
numbers = [10, 20, 30]before = id(numbers)numbers.append(40)after = id(numbers)print(before == after)


Output:
True


Before append:

numbers ----> Object A: [10, 20, 30]


After append:

numbers ----> Object A: [10, 20, 30, 40]

Identity remains the same.
Value changes.


Immutable objects
Immutable objects cannot have their value modified after creation.
x = 10before = id(x)x = x + 5after = id(x)print(before == after)


Output:
False


Before:

x ----------> Object A: 10


Evaluate x + 5:

10 + 5 = 15


After reassignment:

x ----------> Object B: 15

Object A itself is not modified.


Classification
Python Objects
│
├── Mutable
│   ├── list
│   ├── dict
│   ├── set
│   ├── bytearray
│   └── Many user-defined objects
│
└── Immutable
    ├── int
    ├── float
    ├── complex
    ├── bool
    ├── str
    ├── tuple
    ├── range
    ├── frozenset
    ├── bytes
    └── NoneType


Important exception-like situation: Tuple containing a list
A tuple is immutable, but it can contain references to mutable objects.
data = (10, [20, 30])data[1].append(40)print(data)


Output:
(10, [20, 30, 40])


Tuple object
+------------+--------------+
| Ref to 10  | Ref to list  |
+------------+--------------+
      |              |
      v              v
     10        [20, 30, 40]


The tuple's references have not changed. The referenced list has been modified.

We will cover mutable and immutable objects more deeply in Module 2.
9. Namespaces in Python
A namespace is a mapping between names and objects.

Consider:
name = "Adhi"age = 21salary = 25000


Conceptually:
Namespace
+------------+----------------------+
| Name       | Object reference     |
+------------+----------------------+
| name       | ---> "Adhi"          |
| age        | ---> 21              |
| salary     | ---> 25000           |
+------------+----------------------+


Python uses different namespaces to organize names and prevent unrelated parts of programs from interfering unnecessarily.
Types of namespaces
Python Namespaces
│
├── Built-in namespace
│   └── print, len, int, sum, etc.
│
├── Global namespace
│   └── Names defined at module level
│
├── Enclosing namespace
│   └── Names in enclosing functions
│
└── Local namespace
    └── Names inside the current function


Example
x = 100def display():    x = 200    print(x)display()print(x)


Output:
200
100


Global namespace
+------------+
| x -> 100   |
+------------+

Local namespace of display()
+------------+
| x -> 200   |
+------------+


The two x names belong to different scopes.
LEGB rule
For ordinary name lookup inside a function, Python generally searches according to the LEGB rule.
Name lookup
     |
     v
+------------------+
| L - Local        |
+------------------+
     | Not found
     v
+------------------+
| E - Enclosing    |
+------------------+
     | Not found
     v
+------------------+
| G - Global       |
+------------------+
     | Not found
     v
+------------------+
| B - Built-in     |
+------------------+
     | Not found
     v
   NameError


Functions, scope, closures, global and nonlocal will be covered separately in greater depth.
10. Python memory management
Python manages object memory automatically.

Unlike languages where programmers may explicitly allocate and release memory, ordinary Python programs generally rely on the runtime to manage object lifetimes.
High-level architecture
Python Source Code
        |
        v
Python Runtime
        |
        +-- Namespaces and bindings
        |
        +-- Object allocation
        |
        +-- Object references
        |
        +-- Object lifetime management
        |
        +-- Garbage collection
        |
        v
Underlying system memory


Stack and heap memory
Stack / execution frames	Heap / object memory
Associated with active function execution	,Stores Python objects in typical implementations
Contains execution information and local references,	Contains lists, dictionaries, integers and other objects
Frames track function execution	,Objects may outlive a function call

  Conceptual execution frame       Object memory

+----------------------+         +-------------+
| calculate()          |         | Integer: 10 |
|                      |         +-------------+
| a --------------------------->       ^
|                      |               |
| b -------------------+               |
+----------------------+ |              |
                         |              |
                         v              |
                    +-------------+     |
                    | List object |     |
                    | [10,20,30]  |     |
                    +-------------+


This is a conceptual representation, not a literal CPython memory layout. Python frames and implementation details are more complex than the traditional stack-versus-heap model.

Do not memorize the oversimplification that all variables are stored on the stack and all objects on the heap as a universal Python guarantee.
11. Reference counting
CPython primarily uses reference counting to manage object lifetimes, supplemented by a cyclic garbage collector.

Reference counting tracks references to an object.
Example
a = [10, 20]b = ac = a


Step 1: a = [10, 20]

a -------> Object A

Named references shown: 1


Step 2: b = a

a ----+
      +--> Object A
b ----+

Named references shown: 2


Step 3: c = a

a ----+
b ----+--> Object A
c ----+

Named references shown: 3


Now remove references:
del bdel c


a -------> Object A

Named references shown: 1


Finally:
del a


If no other references remain, an ordinary CPython object managed through reference counting can be deallocated.
Inspecting reference counts
import sysnumbers = [10, 20, 30]print(sys.getrefcount(numbers))another = numbersprint(sys.getrefcount(numbers))


The second count will ordinarily be higher because another reference has been introduced.

Important: sys.getrefcount() itself introduces a temporary reference. Runtime and implementation details can also affect the reported count. Do not treat the number of visible variable names as the exact runtime reference count.
12. Garbage collection
Garbage collection helps reclaim memory occupied by objects that are no longer reachable or needed.
Why reference counting alone is insufficient
Consider two lists referencing each other:
a = []b = []a.append(b)b.append(a)


a ----> Object A
            |
            v
        Object B <---- b
            |
            |
            +----> Object A


Now delete the external names:
del adel b


No external names remain.

      +----------------+
      |                |
      v                |
  Object A -------> Object B


The objects reference each other, forming a reference cycle.

Even though the program can no longer reach these objects through its original names, their internal references remain.

CPython's cyclic garbage collector can detect and reclaim eligible unreachable cycles.
Garbage collector module
import gcprint(gc.isenabled())


To request a garbage collection:
gc.collect()


Memory management workflow
Object created
      |
      v
Object referenced and used
      |
      v
External references removed
      |
      v
Is the object still reachable?
      |
  +---+---+
  |       |
 Yes      No
  |       |
 Retain   Eligible for reclamation
          through reference counting
          or garbage collection


Normally, you do not need to call gc.collect() manually. It is more relevant when diagnosing memory behaviour or working with specialized applications.
13. Integer caching and object interning
Priority: OPTIONAL — useful for understanding unexpected identity comparisons.

Creating multiple immutable objects with the same value does not always mean Python allocates separate objects.

CPython may reuse certain existing objects as an optimization.
Integer caching
a = 10b = 10print(a == b)print(a is b)


In typical CPython environments:
True
True


CPython commonly caches integers in the range -5 through 256.

However, identity reuse outside this range can also occur because of compiler optimizations and execution context.
a = 1000b = 1000print(a is b)


Do not assume the result will always be True or always be False.
Conceptual caching diagram
Without object reuse:

a --------> Object A: 10

b --------> Object B: 10


With object reuse:

a ----+
      +---> Existing integer object: 10
b ----+


String interning
Interning is a technique that allows certain equivalent strings to share an object.
import sysa = sys.intern("machine_learning")b = sys.intern("machine_learning")print(a is b)


Output:
True


String interning can improve certain lookup and comparison operations.

But automatic interning behaviour is implementation-dependent.

Interview takeaway: Caching and interning are optimizations, not reasons to replace == with is.
14. Inspecting object memory using sys.getsizeof()
The sys.getsizeof() function reports the size directly attributed to an object in bytes.
import sysa = 10b = 3.14c = "Python"d = [10, 20, 30]print(sys.getsizeof(a))print(sys.getsizeof(b))print(sys.getsizeof(c))print(sys.getsizeof(d))


Actual results depend on the Python implementation, version and system architecture.
Important limitation
For a container such as a list, sys.getsizeof() does not recursively include the sizes of all referenced objects.
List object
+--------------------------+
| Metadata                 |
| Reference 1 ------------+----> Integer object
| Reference 2 ------------+----> String object
| Reference 3 ------------+----> Dictionary object
+--------------------------+
       |
       v
sys.getsizeof(list) measures
the list object's direct size,
not all referenced objects.


This matters when analyzing memory consumption in large datasets.
15. Practical applications
A. DSA — In-place array modification
def reverse_array(numbers):    numbers.reverse()arr = [10, 20, 30]reverse_array(arr)print(arr)


Output:
[30, 20, 10]


The function receives a reference to the same list object. Modifying that object is visible outside the function.
Caller namespace          Function namespace

arr ---------+       +--------- numbers
             |       |
             v       v
         Same list object
         [10, 20, 30]
                |
             reverse()
                |
         [30, 20, 10]


This is essential for understanding in-place algorithms.
B. Software engineering — Avoiding shared configuration bugs
default_config = {    "debug": False,    "timeout": 30}user_config = default_config.copy()user_config["debug"] = Trueprint(default_config)print(user_config)


Output:
{'debug': False, 'timeout': 30}
{'debug': True, 'timeout': 30}


Creating a separate dictionary prevents these top-level modifications from affecting the original configuration. Nested mutable values may still be shared in a shallow copy.
C. AI/ML — Protecting original datasets
original_data = [10, 20, 30, 40]processed_data = original_data.copy()processed_data[0] = 100print(original_data)print(processed_data)


Output:
[10, 20, 30, 40]
[100, 20, 30, 40]


In machine learning, distinguishing copies, views and references is important when working with NumPy arrays, Pandas DataFrames and tensors.

We will revisit this specifically during NumPy and PyTorch.
16. Time and space complexity
Operation	Time complexity	Auxiliary space
Binding a name to an existing object	O(1)	O(1)
Reference assignment b = a	O(1)	O(1)
Identity comparison a is b	O(1)	O(1)
List equality comparison	O(n) worst case*	O(1)*
Shallow list copy	O(n)	O(n)
List append	O(1) amortized	O(1) amortized additional space
Accessing an id() in CPython	O(1)	O(1)
*Assuming constant-time element comparisons and no nested recursive comparison costs.

For equality comparisons involving arbitrary objects, complexity depends on their implemented equality behaviour.
17. Common mistakes
Mistake	Correct understanding
Treating a variable as the object itself	A variable name refers to an object
Assuming assignment copies objects	Assignment creates or changes a binding
Using is instead of == for numbers	Use equality for value comparison
Assuming id() is universally a memory address	It represents identity
Assuming immutable objects cannot contain mutable objects	Tuples can reference mutable objects
Assuming del always destroys an object	It removes a binding or target; other references may remain
Treating reference count as the number of variable names	Runtime references may also exist
Assuming garbage collection immediately releases every object	Timing depends on the implementation
Using sys.getsizeof() as total nested memory usage	It reports direct object size
Depending on integer caching	Caching behaviour is implementation-dependent
18. GitHub-ready revision notes
PYTHON OBJECTS AND MEMORY MANAGEMENT
========================================

1. OBJECTS
   Every Python object has:
   - Identity
   - Type
   - Value

2. IDENTITY
   id(obj) returns an integer representing
   the identity of an object.

3. TYPE
   type(obj) returns the object's type.

4. TYPE CHECKING
   isinstance(obj, type) checks whether an
   object is an instance of a type or subclass.

5. REFERENCES
   Assignment binds names to objects.
   Multiple names may reference one object.

6. EQUALITY VS IDENTITY
   ==     : Equality
   !=     : Inequality
   is     : Same object
   is not : Different objects

7. MUTABILITY
   Mutable objects can change in place.
   Immutable objects cannot change their value.

8. NAMESPACES
   A namespace maps names to objects.

9. LEGB RULE
   Local -> Enclosing -> Global -> Built-in

10. MEMORY MANAGEMENT
    Python automatically manages object memory.

11. REFERENCE COUNTING
    CPython tracks object references.

12. GARBAGE COLLECTION
    CPython can reclaim unreachable
    reference cycles.

13. OBJECT INTERNING
    Certain immutable objects may be reused.

14. MEMORY SIZE
    sys.getsizeof() reports direct object size.

KEY RULES
----------------------------------------
- Assignment is not copying.
- Reassignment is not mutation.
- Equality is not identity.
- Removing a name does not necessarily
  destroy its object.
- Do not rely on implementation-specific
  caching or memory addresses.

  
**Part 1: Objects & Memory Coding Exercises (1–12)**

1. Create five objects of different types and print their identity, type, and value

python
items = [42, 3.14, "Python", True, [1, 2]]
for obj in items:
    print(f"Value: {obj} | Type: {type(obj)} | ID: {id(obj)}")
Use code with caution.

2. Check whether a value is an integer, float, or string using isinstance()

python
val = 99.5
print("Is int?", isinstance(val, int))       # False
print("Is float?", isinstance(val, float))   # True
print("Is str?", isinstance(val, str))       # False
Use code with caution.

3. Create two names referencing the same object and verify their identity

python
a = [10, 20, 30]
b = a
print(id(a) == id(b))  # True
print(a is b)          # True
Use code with caution.

4. Create two separate lists with identical contents and compare equality and identity

python
list1 = [1, 2, 3]
list2 = [1, 2, 3]
print("Equality (==):", list1 == list2)  # True (same contents)
print("Identity (is):", list1 is list2)  # False (different objects in memory)
Use code with caution.

5. Demonstrate reassignment using an integer and mutation using a list

python
# Reassignment (creates a new int object)
num = 10
print("Int before:", id(num))
num = 20
print("Int after: ", id(num))  # Different ID

# Mutation (modifies the same list object in place)
nums = [10, 20]
print("List before:", id(nums))
nums.append(30)
print("List after: ", id(nums))  # Same ID
Use code with caution.

6. Create a list alias and a shallow copy; modify the original and observe both

python
original = [1, 2, 3]
alias = original
shallow = original.copy()

original.append(4)
print("Original:", original)  # [1, 2, 3, 4]
print("Alias:   ", alias)     # [1, 2, 3, 4] (affected)
print("Shallow: ", shallow)   # [1, 2, 3]    (unaffected)
Use code with caution.

7. Write a function that modifies a list without returning it

python
def add_item(data):
    data.append("new_item")

items = ["a", "b"]
add_item(items)
print(items)  # ['a', 'b', 'new_item']
Use code with caution.

8. Demonstrate local and global variables using a function

python
x = "global"

def demo():
    x = "local"
    print("Inside function:", x)

demo()                            # Inside function: local
print("Outside function:", x)     # Outside function: global
Use code with caution.

9. Compare the direct memory sizes of lists containing 10, 100, and 1,000 elements

python
import sys

for size in (10, 100, 1000):
    lst = list(range(size))
    print(f"Length {size}: {sys.getsizeof(lst)} bytes")
Use code with caution.

10. Demonstrate how an additional object reference affects sys.getrefcount()

python
import sys

obj = [1, 2, 3]
print("Initial refcount:", sys.getrefcount(obj))  # 2 (obj + getrefcount argument)

ref2 = obj
print("After adding ref:", sys.getrefcount(obj))  # 3

del ref2
print("After deleting:  ", sys.getrefcount(obj))  # 2
Use code with caution.

11. Create two independent configuration dictionaries and modify one without affecting the other

python
import copy

config1 = {"theme": "dark", "features": ["search", "sync"]}
config2 = copy.deepcopy(config1)

config2["theme"] = "light"
config2["features"].append("offline")

print("Config 1:", config1)  # {'theme': 'dark', 'features': ['search', 'sync']}
print("Config 2:", config2)  # {'theme': 'light', 'features': ['search', 'sync', 'offline']}
Use code with caution.

12. Create a reference cycle and investigate it using the gc module

python
import gc

gc.collect()  # Clear any existing unreachable objects

a = []
b = [a]
a.append(b)   # Cycle: a -> b -> a

del a, b      # Reference counts are still 1, so only GC can clean them up
unreachable = gc.collect()
print("Unreachable objects collected:", unreachable)  # 2
Use code with caution.

Part 2: Objects & Memory Assessment (Questions 1–10)


Question 1
a = [1, 2]
b = a
print(a is b)
• Output: True
• Why: b = a binds b to the exact same list object in memory as a.

Question 2
a = [1, 2]
b = [1, 2]
print(a == b, a is b)
• Output: True False
• Why: == checks value equality (True), while is checks if they are the same object in memory (False, since two separate list literals create two distinct objects).

Question 3
a = 10
b = a
a = 20
print(a, b)
• Output: 20 10
• Why: Reassigning a = 20 points a to a new integer object without changing what b references (10).

Question 4
a = [10, 20]
b = a
b.append(30)
print(a)
• Output: [10, 20, 30]
• Why: a and b alias the same list object, so mutating via b.append(30) updates the list seen by a.

Question 5
a = [1, 2]
b = a.copy()
b.append(3)
print(a, b)
• Output: [1, 2] [1, 2, 3]
• Why: .copy() creates a separate list object, so appending 3 to b leaves a unchanged.

Question 6
print(type(True) is int)
print(isinstance(True, int))
• Outputs:text
False
True
Use code with caution.
• Why: type(True) is bool (not int), so is int is False. However, bool is a subclass of int in Python, so isinstance(True, int) returns True.

Question 7
a = [10, 20]
b = a
del a
print(b)
• Output: [10, 20]
• Why: del a only deletes the name a and lowers the object's reference count by 1; the list remains alive because b still references it.

Question 8
x = 100

def show():
    x = 200
    print(x)

show()
print(x)
• Outputs:text
200
100
Use code with caution.
• Why: x = 200 inside show() creates a separate local variable x that shadows the global x without modifying it.

Question 9
a = (10, [20, 30])
a[1].append(40)
print(a)
• Output: (10, [20, 30, 40])
• Why: Although the outer tuple is immutable (you cannot replace a[1]), the list stored inside index 1 is mutable and can be modified in place.

Question 10
a = [1, 2]
b = a
b = [3, 4]
print(a is b)
print(a, b)
• Outputs:text
False
[1, 2] [3, 4]
Use code with caution.
• Why: b = [3, 4] reassigns b to a brand-new list object rather than mutating [1, 2], breaking the alias between a and b.


Basic


1. What is an object in Python?

Everything in Python—numbers, strings, lists, functions, classes, and even modules—is an object, which is an allocated block of memory containing data (state) and associated operations (methods/behaviors).

2. What are the three properties of an object?

Every Python object has:
• Identity (id): A unique identifier (its memory address in CPython) that never changes once created.
• Type (type): Defines what kind of object it is and what operations it supports; also fixed for the object's lifetime.
• Value: The actual data stored inside the object (which can change if the object is mutable, or remain fixed if immutable).

3. What does id() return?

id(obj) returns a unique integer representing the object's identity during its lifetime—in CPython, this is its memory address.

4. What is the difference between type() and isinstance()?

• type(obj) returns the exact class of an object and does not account for inheritance (type(True) is int is False).
• isinstance(obj, cls) checks if an object is an instance of a class or any of its subclasses, making it the preferred way to check types (isinstance(True, int) is True because bool inherits from int).

Essential


5. Explain identity versus equality.

• Identity (is): Checks whether two names point to the exact same object in memory (id(a) == id(b)).
• Equality (==): Checks whether two objects have the same value (defined by the object's __eq__ method), even if they are stored at different memory locations.

6. What is object aliasing?

Object aliasing occurs when two or more variable names refer to the exact same object in memory (e.g., b = a). Modifying a mutable object through one alias affects what is seen through all other aliases.

7. Does variable assignment copy an object?

No. Assignment (=) only binds a name to an existing object's reference; it never copies data. To duplicate a mutable object, you must explicitly copy it (e.g., .copy(), slicing [:], or copy.deepcopy()).

8. What is the difference between mutation and reassignment?

• Mutation (lst.append(4)): Alters the internal state of an existing mutable object in place without changing its id(), affecting all aliases pointing to it.
• Reassignment (lst =): Binds a variable name to a brand-new object in memory, leaving the original object and any other references to it untouched.

9. Explain mutable and immutable objects.

• Mutable objects (e.g., list, dict, set) allow their internal value/contents to be changed after creation without changing their memory address.
• Immutable objects (e.g., int, float, str, tuple, bool) cannot be altered once created; any "change" creates and returns a new object.

Intermediate


10. Can a tuple contain a mutable object?

Yes. A tuple stores references to objects, and those references cannot be changed (you cannot replace an element at an index). However, if a tuple holds a reference to a mutable object like a list (t = (1,)), that inner list can still be mutated in place (t.append(3)).

11. What is a namespace?

A namespace is a mapping (implemented as a dictionary in Python) from identifier names to object references. Python maintains separate namespaces for built-ins, modules (global), classes, and function calls (local) to prevent naming collisions.

12. Explain the LEGB rule.

LEGB is the order in which Python searches namespaces to resolve a variable name:
1. Local (L): Inside the current function.
2. Enclosing (E): Inside any enclosing functions (for nested functions/closures).
3. Global (G): At the top level of the current module.
4. Built-in (B): Python's preloaded builtins namespace (e.g., len, print).

13. How does Python manage memory?

Python manages memory automatically using a private heap controlled by the Python memory manager. It allocates memory for objects via specialized internal allocators (pymalloc for small objects) and reclaims unused memory primarily through reference counting backed by a cyclic garbage collector.

14. What is reference counting?

Reference counting tracks how many references (variables, container slots, function arguments) currently point to an object. Whenever a reference is created, the count increments; when a reference is deleted or goes out of scope, it decrements. When the count hits 0, CPython immediately deallocates the object.

15. What is a reference cycle?

A reference cycle happens when two or more container objects reference each other directly or indirectly (e.g., a = []; b = [a]; a.append(b)), keeping each object's reference count above 0 even when no external variables point to them anymore.

16. Why does CPython need cyclic garbage collection?

Because reference counting alone cannot reclaim memory from reference cycles—the objects inside a cycle keep each other's reference counts at >= 1 forever. CPython's generational garbage collector (gc module) periodically scans container objects to detect and free unreachable cycles.

19. Does del immediately destroy an object?

No. The del statement only unbinds the variable name from the namespace and decrements the object's reference count by 1. The object is destroyed only if its reference count drops to 0 (or later via cyclic garbage collection).

Advanced


17. What is integer caching?

To optimize performance and save memory, CPython pre-allocates and reuses singleton int objects for small integers in the range -5 to 256 at startup. Any variable assigned an integer in this range points to the exact same cached object in memory.

18. What is string interning?

String interning is an optimization where CPython stores only one copy of certain immutable strings (such as identifier-like strings containing ASCII letters, digits, and underscores) in an internal table so identical strings share the same memory address (is evaluates to True), speeding up dictionary lookups and comparisons.

20. What are the limitations of sys.getsizeof()?

sys.getsizeof() returns only the shallow (direct) memory footprint of an object in bytes—including its Python object header and internal pointer array—not the memory consumed by the objects it references inside containers (such as the elements inside a list or keys/values inside a dict).


  Lesson 1.4 — Mastery tracker

0/10

[ ] Explain identity, type and value
[ ] Use id(), type() and isinstance() independently
[ ] Differentiate equality and identity
[ ] Understand object references and aliasing
[ ] Differentiate mutation and reassignment
[ ] Explain mutable and immutable objects
[ ] Understand namespaces and LEGB
[ ] Explain reference counting and garbage collection
[ ] Complete essential independent coding exercises
[ ] Score at least 8/10 in the assessment


=================================================================================================================================


  **Constants, Variable Annotations, Deletion & Variable Lifetime**

Constants in Python
Definition
A constant is a named value that is intended to remain unchanged during program execution.

For example, a program calculating the area of a circle requires the mathematical constant π.
PI = 3.14159radius = 5area = PI * radius ** 2print(area)


Output:
78.53975


Variable vs constant
Program Data
|
+-- Variables
|   |
|   +-- Values intended to change
|   +-- Examples:
|       age
|       salary
|       total_marks
|
+-- Constants
    |
    +-- Values intended to remain unchanged
    +-- Examples:
        PI
        MAX_ATTEMPTS
        SECONDS_PER_MINUTE


Unlike some programming languages, Python does not provide a general-purpose keyword that makes an ordinary variable binding permanently constant.
Constant naming convention
According to PEP 8, constants are generally written using uppercase letters, with underscores separating words.
PI = 3.14159MAX_ATTEMPTS = 3SECONDS_PER_MINUTE = 60MINIMUM_AGE = 18MAX_FILE_SIZE = 1024


This is a convention, not a runtime restriction.
PI = 3.14159PI = 10print(PI)


Output:
10


Python permits this reassignment, even though it violates the intended meaning of the constant.
3. Why constants are important
Consider this program:
salary = 50000tax = salary * 0.10final_salary = salary - tax


The value 0.10 is embedded directly in the calculation. A number used without clear explanation like this is sometimes called a magic number.

A better approach is:
TAX_RATE = 0.10salary = 50000tax = salary * TAX_RATEfinal_salary = salary - tax


Benefits include readability, maintainability, easier configuration changes and fewer repeated unexplained values.
Practical architecture
Application
|
+-- Configuration constants
|   +-- TAX_RATE
|   +-- MAX_ATTEMPTS
|   +-- TIMEOUT
|
+-- Program variables
|   +-- salary
|   +-- attempts
|   +-- elapsed_time
|
+-- Business logic
    +-- Uses variables and constants
    +-- Produces results


4. Literals in Python
Definition
A literal is a notation in source code representing a value directly.
age = 21name = "Python"price = 99.5


Here:
Identifier	Literal
age	21
name	"""Python"""
price	99.5
Classification
Python Literal Forms
|
+-- Numeric literals
|   +-- Integer: 100
|   +-- Floating-point: 3.14
|   +-- Imaginary: 4j
|
+-- String literals
|   +-- "Python"
|   +-- 'Hello'
|
+-- Bytes literals
|   +-- b"Hello"
|
+-- Boolean values
|   +-- True
|   +-- False
|
+-- Special values
|   +-- None
|   +-- ...
|
+-- Container displays
    +-- List: [1, 2, 3]
    +-- Dictionary: {"a": 1}
    +-- Set: {1, 2, 3}
    +-- Tuple expression: (1, 2, 3)


Strictly speaking, Python's grammar distinguishes container displays and certain expressions from lexical literals. Beginner textbooks often group them together as literal forms.
Literal vs variable vs symbolic constant
PI = 3.14159radius = 5


PI          --> Constant name by convention

3.14159     --> Floating-point literal

radius      --> Variable name

5           --> Integer literal


All these data types and their representations will be studied individually in Module 2.
5. Constants and immutability are different
This distinction is important.
MAX_MARKS = 100MAX_MARKS = 200


Integers are immutable objects, but the name MAX_MARKS can still be rebound.
Before reassignment:

MAX_MARKS -------> Integer object: 100


After reassignment:

MAX_MARKS -------> Integer object: 200


The integer 100 was not modified.
The name was rebound.


Constant	Immutable object
Describes the intended behaviour of a name	Describes the behaviour of an object
Intended not to be reassigned	Cannot have its value modified in place
Usually enforced through convention or static checking	Enforced by the object's implementation
Example: MAX_MARKS	Example: integer 100
A constant name can even refer to a mutable object.
SUPPORTED_LANGUAGES = ["Python", "Java"]SUPPORTED_LANGUAGES.append("C++")print(SUPPORTED_LANGUAGES)


Output:
['Python', 'Java', 'C++']


Uppercase naming does not make the list immutable.

If the collection should not support adding or replacing elements, a tuple may be more appropriate:
SUPPORTED_LANGUAGES = ("Python", "Java")


6. Variable annotations
Python supports specifying the intended type of a variable using annotations.
Syntax
variable_name: type = value


Examples:
age: int = 21salary: float = 25000.0name: str = "Adhi"is_employed: bool = False


Syntax breakdown
age : int = 21
 |     |     |
 |     |     +-- Assigned value
 |     |
 |     +-------- Type annotation
 |
 +-------------- Variable name


Annotations improve documentation, editor assistance and static type analysis.
Without annotations
age = 21name = "Adhi"


With annotations
age: int = 21name: str = "Adhi"


Both are valid Python programs.
7. Do annotations enforce data types?
No. Ordinary Python type annotations do not automatically enforce types at runtime.

Consider:
age: int = 21age = "Twenty-one"print(age)print(type(age))


Output:
Twenty-one
<class 'str'>


Python executes this program normally, although a static type checker may report an error.
Internal working
Source code:

age: int = 21
       |
       v
Type annotation describes
the intended type.
       |
       v
Python binds age to integer 21.


Later:

age = "Twenty-one"
       |
       v
Python binds age to a string.
       |
       v
No automatic runtime type enforcement.


Python remains dynamically typed even when annotations are used.
8. Annotation without initialization
Python allows a variable annotation without an assigned value.
age: int


However, this statement does not bind age to an actual value.

In a fresh module:
age: intprint(age)


Output:
NameError: name 'age' is not defined


Comparison
Statement	Annotation	Value assigned
age = 21	No	Yes
age: int	Yes	No
age: int = 21	Yes	Yes
age = None	No	Yes — None
age: int
    |
    +-- Intended type specified
    +-- No object bound to age


age: int = 21
    |
    +-- Intended type specified
    +-- age refers to integer 21


9. Type hints for collections
Modern Python supports describing the expected element types inside collections.
Lists
marks: list[int] = [85, 90, 95]


Dictionaries
student_marks: dict[str, int] = {    "Python": 90,    "DSA": 85}


Tuples
coordinates: tuple[int, int] = (10, 20)


Sets
unique_ids: set[int] = {101, 102, 103}


Multiple possible types
value: int | float = 10value = 3.14


Optional values
student_name: str | None = None


This indicates that student_name is intended to contain either a string or None.
student_name
     |
     +-- Allowed by annotation: str
     |   +-- "Adhi"
     |
     +-- Allowed by annotation: None
         +-- None


These examples use modern annotation syntax. Built-in collection generics such as list[int] are supported from Python 3.9, and the union syntax int | float from Python 3.10.

We will explore advanced annotations when studying functions, OOP and software engineering.
10. Creating constants using Final
Python's typing module provides Final, which tells static type checkers that a name should not be reassigned.
from typing import FinalPI: Final[float] = 3.14159MAX_ATTEMPTS: Final[int] = 3


If you write:
MAX_ATTEMPTS = 10


A suitable static type checker can report an error.

However, Python itself does not prevent the reassignment at runtime.
Comparison
Technique	Communicates intention	Static checking	Runtime enforcement
PI = 3.14	Yes, naming convention	Not inherently	No
PI: float = 3.14	Yes, type intention	Type compatibility	No
PI: Final[float] = 3.14	Yes, constant intention	Reassignment detection	No
Final also does not make a mutable object immutable.
11. Static type checking vs runtime type checking
Static type checking
Analyzes your source code for potential type-related problems without needing to execute the relevant program logic.

Examples of tools are mypy and Pyright.
Runtime type checking
Checks an object's type during execution.
age = 21if isinstance(age, int):    print("Valid integer")else:    print("Invalid type")


Comparison diagram
Python Source Code
       |
       +---------------------------+
       |                           |
       v                           v
Static Type Checker          Python Runtime
       |                           |
Analyzes annotations         Executes program
       |                           |
Reports potential            Checks types when
type inconsistencies         operations require it
       |                           |
mypy / Pyright               isinstance(), TypeError


Professional software often uses both approaches, particularly when working with APIs, user inputs, configuration and data-processing pipelines.
12. Deleting variables using del
The del statement can remove a name binding.
Syntax
del variable_name


Example
x = 100print(x)del xprint(x)


Output:
100
NameError: name 'x' is not defined


Internal working
Before del x:

Namespace
+----------------+
| x ------------+----> Object: 100
+----------------+


After del x:

Namespace
+----------------+
|                |
+----------------+

The name x no longer exists.


Deleting a name does not necessarily destroy the corresponding object.
13. Deleting variables with shared references
a = [10, 20, 30]b = adel aprint(b)


Output:
[10, 20, 30]


Reference diagram
Before del a:

a --------+
          +-------> [10, 20, 30]
b --------+


After del a:

b ----------------> [10, 20, 30]

The list object remains accessible
through the name b.


Deleting the name a does not remove the list while other references keep it alive.

This is directly connected to the reference counting and garbage collection concepts we covered in Lesson 1.4.
Deleting multiple names
a = 10b = 20c = 30del a, b, c


All three bindings are removed from the relevant namespace.
14. Deletion vs assignment to None
These operations are not equivalent.
Assignment to None
x = 100x = Noneprint(x)


Output:
None


Deletion
x = 100del xprint(x)


Output:
NameError: name 'x' is not defined


Diagram
Operation 1: x = None

x -----------> None object

Name exists: YES


Operation 2: del x

x no longer exists in the namespace.

Name exists: NO


x = None	del x
Rebinds the name	Removes the binding
Name remains defined	Name may become undefined
Object is accessible as None	Subsequent lookup may raise NameError
Useful for representing missing values	Useful for removing unwanted bindings
15. Deleting collection elements
del can also remove elements from mutable collections.
List
numbers = [10, 20, 30, 40]del numbers[1]print(numbers)


Output:
[10, 30, 40]


Dictionary
student = {    "name": "Adhi",    "marks": 90}del student["marks"]print(student)


Output:
{'name': 'Adhi'}


Deleting a list slice
numbers = [10, 20, 30, 40, 50]del numbers[1:4]print(numbers)


Output:
[10, 50]


Detailed list and dictionary deletion operations will be covered in their respective data structure lessons.
16. Variable scope
Definition
Scope determines the region of a program in which a name can be accessed directly.

The four ordinary name lookup categories in Python are:
Python Variable Scope
|
+-- Local (L)
|   +-- Inside the current function
|
+-- Enclosing (E)
|   +-- Inside enclosing functions
|
+-- Global (G)
|   +-- Current module
|
+-- Built-in (B)
    +-- Python built-in names


This gives us the LEGB rule.
17. Local variables
A variable bound inside a function is normally local to that function.
def display():    message = "Hello Python"    print(message)display()


Output:
Hello Python


Trying to access that local variable outside the function:
print(message)


Produces a NameError, assuming no separate global name message exists.
Diagram
Module Namespace
|
+-- display()
    |
    +-- Local Namespace
        |
        +-- message -> "Hello Python"


Outside display():

message is not directly accessible.


18. Global variables
A name defined at the module level is generally called a global variable.
salary = 25000def display():    print(salary)display()


Output:
25000


The function can read the global variable when there is no conflicting local binding.
Diagram
Global Namespace
|
+-- salary -> 25000
|
+-- display()
    |
    +-- Search local namespace
    |   +-- salary not found
    |
    +-- Search global namespace
        +-- salary found: 25000


A global variable is global to its module, not automatically to every Python module.
19. Variable shadowing
Variable shadowing occurs when a name in an inner scope hides a name with the same spelling in an outer scope.
x = 100def calculate():    x = 200    print(x)calculate()print(x)


Output:
200
100


Internal representation
Global Namespace
+----------------+
| x ---> 100     |
+----------------+

Local Namespace: calculate()
+----------------+
| x ---> 200     |
+----------------+

Inside calculate():
    x resolves to 200

Outside calculate():
    x resolves to 100


These are separate name bindings.
20. The global keyword
The global keyword tells Python that a name in the current code block refers to the module-level binding.
count = 0def increment():    global count    count = count + 1increment()increment()print(count)


Output:
2


Working diagram
Global Namespace
|
+-- count = 0
|
+-- increment()
    |
    +-- global count
    |
    +-- Rebind global count to count + 1


First call:  count = 1
Second call: count = 2


Professional recommendation
Avoid unnecessary mutable global state because it can make programs harder to test, debug and maintain.

A function receiving values and returning results is often preferable.
def increment(count):    return count + 1count = 0count = increment(count)count = increment(count)print(count)


This approach makes the function's inputs and outputs explicit.
21. Enclosing scope and nonlocal
The nonlocal keyword allows a nested function to rebind a name from an enclosing function scope.
def outer():    count = 0    def inner():        nonlocal count        count = count + 1    inner()    inner()    print(count)outer()


Output:
2


Global Namespace
|
+-- outer()
    |
    +-- count = 0
    |
    +-- inner()
        |
        +-- nonlocal count
        |
        +-- Updates outer's count


Priority: DO LATER in depth. Nested functions, closures and advanced scope behaviour will be revisited during the functions module.
22. Variable lifetime
Variable scope and lifetime are related but different.
Scope	Lifetime
Where a name can be accessed	How long a binding or object remains available
Concerns visibility	Concerns existence over time
Determined by program structure and lookup rules	Depends on execution and object references
Local variable example
def calculate():    total = 100    return totalresult = calculate()print(result)


Output:
100


Lifecycle diagram
Program begins
      |
      v
Call calculate()
      |
      v
Function execution frame created
      |
      v
total is bound to integer 100
      |
      v
Function returns the object
      |
      v
result refers to integer 100
      |
      v
Function call finishes
      |
      v
Object remains accessible through result


The local name total is not ordinarily accessible outside the function, but the returned object can continue to exist.

This is why variable binding lifetime and object lifetime must not be confused.
23. Common variable-related errors
A. NameError
Occurs when Python cannot resolve a requested name.
print(score)


If score is undefined:
NameError: name 'score' is not defined


B. UnboundLocalError
Occurs when a local variable is referenced before it has been bound to a value.
x = 10def update():    print(x)    x = 20update()


This raises UnboundLocalError.

Why? Python determines that x is local to update() because it is assigned inside the function, unless a declaration such as global or nonlocal changes that behaviour.
Function: update()
|
+-- Python identifies assignment to x
|
+-- x is treated as a local name
|
+-- print(x)
|   |
|   +-- Local x has no assigned value yet
|
+-- UnboundLocalError


UnboundLocalError is a subclass of NameError.
C. TypeError
Occurs when an operation is incompatible with an object's type or other applicable type-related requirements.
age = 21print(age + " years")


Error:
TypeError


One appropriate correction is:
print(str(age) + " years")


D. ValueError
Can occur when an operation receives a suitable type of argument but an inappropriate value.
age = int("Python")


Error:
ValueError


The string cannot be interpreted as an integer.
Error classification
Variable and Type Errors
|
+-- NameError
|   +-- Name cannot be resolved
|   |
|   +-- UnboundLocalError
|       +-- Local name used before binding
|
+-- TypeError
|   +-- Incompatible type or operation
|
+-- ValueError
    +-- Inappropriate value


24. Practical applications
A. DSA — Algorithm state
numbers: list[int] = [10, 20, 30, 40]total: int = 0count: int = 0for number in numbers:    total += number    count += 1print(total / count)


Output:
25.0


Time complexity: O(n).

Auxiliary space: O(1), under standard fixed-size arithmetic assumptions.

An empty input would require additional handling to avoid division by zero.
B. Software engineering — Configuration
from typing import FinalMAX_LOGIN_ATTEMPTS: Final[int] = 3REQUEST_TIMEOUT: Final[int] = 30failed_attempts: int = 0is_authenticated: bool = False


C. AI/ML — Model hyperparameters
from typing import FinalLEARNING_RATE: Final[float] = 0.001BATCH_SIZE: Final[int] = 32EPOCHS: Final[int] = 100current_epoch: int = 0training_loss: float = 0.0


Machine Learning Training
|
+-- Configuration
|   +-- LEARNING_RATE
|   +-- BATCH_SIZE
|   +-- EPOCHS
|
+-- Changing Training State
    +-- current_epoch
    +-- training_loss
    +-- model parameters


Separating configuration from changing program state makes experiments easier to understand and reproduce.
25. Common mistakes and best practices
Mistake	Best practice
Assuming uppercase names enforce constants	Understand that uppercase is a convention
Assuming Final enforces immutability	Use it for static reassignment checking
Assuming type hints enforce runtime types	Validate explicitly where required
Using an annotated but uninitialized variable	Bind a value before accessing it
Excessive global variables	Prefer function parameters and return values
Assuming del destroys an object	Understand references and object lifetime
Confusing scope with lifetime	Distinguish visibility from existence
Using unexplained magic numbers	Use meaningful named constants
Reusing built-in names	Choose non-conflicting identifiers
26. GitHub-ready revision notes
CONSTANTS, ANNOTATIONS, SCOPE AND LIFETIME
=========================================

1. CONSTANTS
   Constants are names intended to remain
   unchanged during program execution.

   PI = 3.14159
   MAX_ATTEMPTS = 3

   Uppercase naming is a convention,
   not runtime enforcement.

2. LITERALS
   Direct representations of values.

   10          Integer
   3.14        Floating-point
   "Python"    String
   True        Boolean

3. VARIABLE ANNOTATIONS
   Specify intended data types.

   age: int = 21
   name: str = "Adhi"

   Annotations do not automatically
   enforce runtime types.

4. FINAL
   from typing import Final

   PI: Final[float] = 3.14

   Static type checkers can detect
   reassignment of Final names.

5. DELETION
   del variable

   Removes a name binding.
   Does not necessarily destroy the object.

6. NONE VS DEL

   x = None  -> Name exists.
   del x     -> Binding is removed.

7. SCOPE

   Local
      |
      v
   Enclosing
      |
      v
   Global
      |
      v
   Built-in

   This is the LEGB lookup rule.

8. VARIABLE LIFETIME
   Concerns how long bindings and objects
   remain available.

9. SHADOWING
   An inner name hides an outer name
   with the same spelling.

10. ERRORS

   NameError:
   Name cannot be resolved.

   UnboundLocalError:
   Local variable accessed before binding.

   TypeError:
   Incompatible operation or type.

   ValueError:
   Inappropriate argument value.

KEY PRINCIPLES
-----------------------------------------
- Constants are not automatically immutable.
- Annotations do not enforce runtime types.
- Assignment is not copying.
- Deletion is not necessarily destruction.
- Scope is not lifetime.
- Prefer explicit inputs and outputs
  over unnecessary global state.


27. Independent coding exercises
Beginner to advanced
No.	Level	Exercise

  
Part 1: Coding Exercises (1–14)


1. Create five meaningful constants for a banking application

Program:
python
MIN_BALANCE = 1000
MAX_DAILY_WITHDRAWAL = 50000
SAVINGS_INTEREST_RATE = 0.04
OVERDRAFT_FEE = 250
BANK_CODE = "HDFC0001"

print(MIN_BALANCE, MAX_DAILY_WITHDRAWAL, SAVINGS_INTEREST_RATE, OVERDRAFT_FEE, BANK_CODE)
Use code with caution.
Output:
text
1000 50000 0.04 250 HDFC0001
Use code with caution.

2. Calculate the circumference and area of a circle using a constant PI

Program:
python
PI = 3.14159
radius = 5

circumference = 2 * PI * radius
area = PI * (radius ** 2)

print("Circumference:", round(circumference, 2))
print("Area:", round(area, 2))
Use code with caution.
Output:
text
Circumference: 31.42
Area: 78.54
Use code with caution.

3. Create annotated variables of five different data types

Program:
python
age: int = 22
gpa: float = 8.9
student_name: str = "Ananya"
is_graduated: bool = False
skills: list[str] = ["Python", "SQL"]

print(age, gpa, student_name, is_graduated, skills)
Use code with caution.
Output:
text
22 8.9 Ananya False ['Python', 'SQL']
Use code with caution.

4. Demonstrate the difference between assigning None and deleting a name

Program:
python
# Assigning None keeps the name alive in the namespace
x = 50
x = None
print("After x = None:", x)

# Deleting the name removes it completely
y = 50
del y
try:
    print(y)
except NameError as e:
    print("After del y:", e)
Use code with caution.
Output:
text
After x = None: None
After del y: name 'y' is not defined
Use code with caution.

5. Demonstrate that type hints do not enforce types at runtime

Program:
python
count: int = 10
count = "ten"  # Allowed at runtime because Python ignores type hints during execution
print(count, type(count))
Use code with caution.
Output:
text
ten <class 'str'>
Use code with caution.

6. Write a program demonstrating local and global variables

Program:
python
app_mode = "Production"  # Global variable

def check_env():
    local_timeout = 30   # Local variable
    print("Inside:", app_mode, local_timeout)

check_env()
print("Outside:", app_mode)
Use code with caution.
Output:
text
Inside: Production 30
Outside: Production
Use code with caution.

7. Create a function that increments a global counter

Program:
python
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print("Counter:", counter)
Use code with caution.
Output:
text
Counter: 2
Use code with caution.

8. Rewrite exercise 7 without using global state

Program:
python
def increment(count: int) -> int:
    return count + 1

counter = 0
counter = increment(counter)
counter = increment(counter)
print("Counter:", counter)
Use code with caution.
Output:
text
Counter: 2
Use code with caution.

9. Create two names referring to a list, delete one and access the other

Program:
python
list_a = [10, 20, 30]
list_b = list_a

del list_a
print("list_b:", list_b)
Use code with caution.
Output:
text
list_b: [10, 20, 30]
Use code with caution.

10. Demonstrate variable shadowing inside a function

Program:
python
status = "Offline"

def connect():
    status = "Online"  # Shadows the global 'status'
    print("Inside function:", status)

connect()
print("Outside function:", status)
Use code with caution.
Output:
text
Inside function: Online
Outside function: Offline
Use code with caution.

11. Build a salary calculator using named tax and allowance constants

Program:
python
HRA_RATE = 0.20
DA_RATE = 0.10
TAX_RATE = 0.12

basic_salary = 50000
hra = basic_salary * HRA_RATE
da = basic_salary * DA_RATE
gross_salary = basic_salary + hra + da
tax = gross_salary * TAX_RATE
net_salary = gross_salary - tax

print("Gross Salary:", gross_salary)
print("Net Salary:", net_salary)
Use code with caution.
Output:
text
Gross Salary: 65000.0
Net Salary: 57200.0
Use code with caution.

12. Create an ML configuration using annotated hyperparameters and Final

Program:
python
from typing import Final

MODEL_NAME: Final[str] = "ResNet50"
MAX_EPOCHS: Final[int] = 50
learning_rate: float = 0.001
batch_size: int = 32
use_dropout: bool = True

print(f"Model: {MODEL_NAME}, Epochs: {MAX_EPOCHS}, LR: {learning_rate}, Batch: {batch_size}")
Use code with caution.
Output:
text
Model: ResNet50, Epochs: 50, LR: 0.001, Batch: 32
Use code with caution.

13. Demonstrate UnboundLocalError and correct it in two different ways

Program:
python
score = 10

# 1. Triggering UnboundLocalError
def broken():
    try:
        print(score)
        score = 20
    except UnboundLocalError as e:
        print("Error:", e)

# Fix A: Use 'global' to modify the global variable
def fix_global():
    global score
    print("Fix A (before):", score)
    score = 20

# Fix B: Pass as parameter and return new value (pure function)
def fix_parameter(current_score: int) -> int:
    print("Fix B (before):", current_score)
    return 30

broken()
fix_global()
print("After Fix A:", score)
score = fix_parameter(score)
print("After Fix B:", score)
Use code with caution.
Output:
text
Error: cannot access local variable 'score' where it is not associated with a value
Fix A (before): 10
After Fix A: 20
Fix B (before): 20
After Fix B: 30
Use code with caution.

14. Create a nested counter function using nonlocal

Program:
python
def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

counter = make_counter()
print(counter())
print(counter())
print(counter())
Use code with caution.
Output:
text
1
2
3
Use code with caution.

Part 2: Lesson 1.5 Competency Test (Questions 1–10)


Question 1

Code:
python
PI = 3.14
PI = 10
print(PI)
Use code with caution.
Output: 10 (Python does not enforce constants at runtime; ALL_CAPS is only a naming convention.)

Question 2

Code:
python
x: int = 10
x = 'Python'
print(type(x))
Use code with caution.
Output: <class 'str'> (Type annotations are ignored at runtime; Python remains dynamically typed.)

Question 3

Code:
python
x: int
print(x)
Use code with caution.
Output / Error: NameError: name 'x' is not defined (A variable annotation without assignment reserves metadata in __annotations__ but does not create or bind the variable in memory.)

Question 4

Code:
python
a = [1, 2, 3]
b = a
del a
print(b)
Use code with caution.
Output: [1, 2, 3] (del a removes the name a, while b still references the list object.)

Question 5

Code:
python
x = 10
x = None
print(x)
Use code with caution.
Output: None

Question 6

Code:
python
x = 100

def show():
    x = 200
    print(x)

show()
print(x)
Use code with caution.
Output:
text
200
100
Use code with caution.

Question 7

Code:
python
x = 10

def update():
    global x
    x = 20

update()
print(x)
Use code with caution.
Output: 20

Question 8

Code:
python
x = 10

def update():
    print(x)
    x = 20

update()
Use code with caution.
Output / Error: UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
Why: Because x = 20 appears inside update(), Python compiles x as a local variable throughout the entire function scope. When print(x) runs first, that local x has not been assigned a value yet.

Question 9

Code:
python
numbers = [10, 20, 30, 40]
del numbers[1]
print(numbers)
Use code with caution.
Output: [10, 30, 40] (del numbers[1] deletes the element at index 1, which is 20.)

Question 10

Code:
python
from typing import Final
X: Final[int] = 10
X = 20
print(X)
  Output / Behavior:
• At runtime: Prints 20 without any error, because Python does not enforce Final during execution.
• Static type checker (e.g., mypy, pyright): Reports an error such as Cannot assign to final name "X".
                                                                                                                    
                                                                                                                    Python syllabus tracker
1/9

Based on your self-reported completion[x] 
01 — Variables, data types and operators9 subtopics
1. Variables and identifiers

2. Assignment and unpacking

3. Objects, references and memory

4. Constants and type annotations

5. Built-in data types

6. Type conversion

7. Mutability and hashability

8. All operator categories

9. Operator precedence and associativity

[ ] 
02 — Conditionals and loops13 subtopics
1. Boolean expressions and truthiness

2. if, elif and else

3. Nested conditionals

4. Conditional expressions

5. match-case

6. for loop

7. while loop

8. range()

9. Nested loops

10. break, continue and pass

11. Loop else

12. Pattern programming

13. Dry runs and complexity

[ ] 
03 — Strings and collections11 subtopics
1. Strings, indexing and slicing

2. String methods and formatting

3. Lists and list methods

4. Tuples and unpacking

5. Sets and set operations

6. Dictionaries and dictionary methods

7. Comprehensions

8. Shallow and deep copying

9. Sorting and searching

10. Collections module

11. DSA applications

[ ] 
04 — Functions, recursion and scope13 subtopics
1. Function definition and invocation

2. Parameters and arguments

3. Positional and keyword arguments

4. Default arguments

5. *args and **kwargs

6. Return values

7. Lambda functions

8. Scope and LEGB

9. global and nonlocal

10. Recursion and call stack

11. Higher-order functions

12. Closures

13. Function annotations

[ ] 
05 — Object-oriented programming15 subtopics
1. Classes and objects

2. Constructors and self

3. Instance and class attributes

4. Instance, class and static methods

5. Encapsulation

6. Inheritance

7. Polymorphism

8. Abstraction

9. Method overriding

10. Multiple inheritance and MRO

11. Composition

12. Magic methods

13. Operator overloading

14. Dataclasses

15. Practical OOP projects

[ ] 
06 — Exception handling and file handling12 subtopics
1. Errors and exceptions

2. Exception hierarchy

3. try, except, else and finally

4. raise and assert

5. Custom exceptions

6. File opening modes

7. Reading and writing files

8. Context managers

9. Text and binary files

10. CSV and JSON

11. File paths using pathlib

12. Robust file-based applications

[ ] 
07 — Modules, packages and virtual environments11 subtopics
1. Creating modules

2. Import mechanisms

3. Standard library

4. __name__ and __main__

5. Packages and __init__.py

6. Absolute and relative imports

7. pip and dependencies

8. Virtual environments

9. requirements.txt

10. Project directory structure

11. Dependency management

[ ] 
08 — Iterators, generators and decorators13 subtopics
1. Iterable vs iterator

2. iter() and next()

3. Iterator protocol

4. Custom iterators

5. Generators and yield

6. Generator expressions

7. Lazy evaluation

8. Memory efficiency

9. Closures revision

10. Function decorators

11. Decorators with arguments

12. functools.wraps

13. Practical applications

[ ] 
09 — Debugging, testing and clean code16 subtopics
1. Reading tracebacks

2. Debugging techniques

3. Python debugger

4. Logging

5. Assertions

6. Unit testing

7. unittest and pytest

8. Test cases and edge cases

9. PEP 8

10. Meaningful naming

11. Clean functions

12. Docstrings

13. Type hints

14. Refactoring

15. Project organization

16. Final independent Python project
                                                                                                                    
                                                                                                                    Our learning method
ADHI TECHNICAL LEARNING SYSTEM
================================

        Understand the concept
                 |
                 v
        Understand internal working
                 |
                 v
        Implement independently
                 |
                 v
        Practise coding problems
                 |
                 v
        Debug and test edge cases
                 |
                 v
        Understand practical applications
                 |
                 v
        Prepare interview questions
                 |
                 v
        Pass competency assessment
                 |
                 v
        Prepare original revision notes
                 |
                 v
        Move to the next topic
                                                                                                                    
=++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
  
Topic 02 — Conditionals and Loops
ADHI | Python Mastery | Module 2

Conditionals and loops form the foundation of programming logic, problem-solving, algorithms and automation. Almost every significant program involves making decisions and repeating operations.


Conditionals and loops — Master tracker
0/82

2.1 — Control flow and Boolean expressions0/6 completed[ ] Sequential execution
[ ] Control flow
[ ] Decision-making
[ ] Boolean expressions
[ ] Truthiness and falsiness
[ ] Short-circuit evaluation
2.2 — Conditional statements0/7 completed[ ] if statement
[ ] if-else statement
[ ] if-elif-else ladder
[ ] Nested if statements
[ ] Independent if vs elif
[ ] Conditional expressions
[ ] Chained comparisons
2.3 — Structural pattern matching0/6 completed[ ] match-case syntax
[ ] Literal patterns
[ ] OR patterns
[ ] Wildcard patterns
[ ] Guards
[ ] Practical applications
2.4 — While loop0/7 completed[ ] Syntax and execution
[ ] Initialization, condition and update
[ ] Counter-controlled loops
[ ] Sentinel-controlled loops
[ ] Infinite loops
[ ] Input validation
[ ] Dry runs
2.5 — For loop0/7 completed[ ] Iterables
[ ] for loop syntax
[ ] range()
[ ] Positive and negative steps
[ ] Traversing strings and collections
[ ] enumerate()
[ ] zip()
2.6 — Nested loops0/6 completed[ ] Nested for loops
[ ] Nested while loops
[ ] Mixed nested loops
[ ] Dependent and independent loops
[ ] Matrix traversal
[ ] Time complexity
2.7 — Loop control statements0/6 completed[ ] break
[ ] continue
[ ] pass
[ ] Loop else
[ ] Nested loop control
[ ] Early termination
2.8 — Logical and numerical programming0/9 completed[ ] Digit extraction
[ ] Reversing numbers
[ ] Palindromes
[ ] Armstrong numbers
[ ] Prime numbers
[ ] Factorials
[ ] Fibonacci sequence
[ ] GCD and LCM
[ ] Counting and accumulation
2.9 — Pattern programming0/8 completed[ ] Square patterns
[ ] Rectangular patterns
[ ] Triangles
[ ] Inverted triangles
[ ] Pyramids
[ ] Diamond patterns
[ ] Number patterns
[ ] Character patterns
2.10 — DSA and complexity0/8 completed[ ] Array traversal
[ ] Linear search
[ ] Largest and smallest element
[ ] Frequency counting
[ ] Brute-force approaches
[ ] Time complexity of loops
[ ] Space complexity
[ ] Optimization
2.11 — Practical implementation0/6 completed[ ] Menu-driven applications
[ ] ATM simulation
[ ] Login validation
[ ] Student grading system
[ ] ML training loop intuition
[ ] Data filtering
2.12 — Comprehensive assessment0/6 completed[ ] Conceptual recall
[ ] Output prediction
[ ] Error identification
[ ] Independent coding
[ ] Interview preparation
[ ] Competency test

  Lesson 2.1 — Control Flow & Boolean Expressions
5. What is control flow?
Control flow refers to the order in which statements, instructions and expressions are executed in a program.

By default, ordinary Python statements execute sequentially, from top to bottom. However, control structures allow us to change this execution order.
PROGRAM CONTROL FLOW
====================

Control Flow
|
+-- Sequential Execution
|   |
|   +-- Statements execute in order
|
+-- Selection / Decision Making
|   |
|   +-- if
|   +-- if-else
|   +-- if-elif-else
|   +-- match-case
|
+-- Iteration / Repetition
|   |
|   +-- for loop
|   +-- while loop
|
+-- Control Transfer
    |
    +-- break
    +-- continue
    +-- return
    +-- raise


These are the fundamental mechanisms we use to control program execution.
6. Sequential execution
In sequential execution, instructions execute one after another in their written order.
Example
a = 10b = 20total = a + bprint(total)


Output:
30


Execution diagram
       +---------+
       |  START  |
       +----+----+
            |
            v
       +---------+
       | a = 10  |
       +----+----+
            |
            v
       +---------+
       | b = 20  |
       +----+----+
            |
            v
     +---------------+
     | total = a + b |
     +------+--------+
            |
            v
     +---------------+
     | print(total)  |
     +------+--------+
            |
            v
       +---------+
       |   END   |
       +---------+


Sequential execution does not involve choosing between alternative paths or repeating instructions.
7. Selection or decision-making
Selection allows a program to choose which instructions to execute based on a condition.

Consider a student grading application.
marks = 75if marks >= 40:    print("Pass")else:    print("Fail")


Output:
Pass


Flowchart
             START
               |
               v
          marks = 75
               |
               v
        +---------------+
        | marks >= 40 ? |
        +-------+-------+
                |
       +--------+--------+
       |                 |
      True              False
       |                 |
       v                 v
  print("Pass")     print("Fail")
       |                 |
       +--------+--------+
                |
                v
               END


Only the selected branch is executed.
8. Iteration or repetition
Iteration allows a block of instructions to execute repeatedly.
Without a loop
print("Python")print("Python")print("Python")print("Python")print("Python")


Using a loop
for i in range(5):    print("Python")


Both produce five lines containing Python.
Loop flowchart
             START
               |
               v
        Initialization
               |
               v
       +----------------+
       | Loop condition |
       +-------+--------+
               |
       +-------+-------+
       |               |
      True            False
       |               |
       v               v
   Execute body       END
       |
       v
   Update state
       |
       +------------> Check condition again


This diagram represents a general condition-controlled loop, such as a while loop. Python's for loop instead obtains successive elements from an iterable until it is exhausted.
Comparison
Sequential	Selection	Iteration
Execute in order	Choose a path	Repeat instructions
No condition required	Based on a condition or pattern	Based on iteration or condition
Basic calculations	if, else	for, while
9. Boolean expressions
A Boolean expression is an expression that evaluates to a Boolean value, either True or False.
print(10 > 5)print(10 == 5)print(10 != 5)


Output:
True
False
True


Boolean expressions are commonly used to control conditional statements and loops.
Boolean Expression
        |
        v
 Evaluate Expression
        |
   +----+----+
   |         |
  True      False


10. Comparison operators
Operator	Meaning	Example	Result
==	Equal to	10 == 10	True
!=	Not equal to	10 != 5	True
>	Greater than	10 > 5	True
<	Less than	10 < 5	False
>=	Greater than or equal to	10 >= 10	True
<=	Less than or equal to	10 <= 5	False
Example
age = 21is_eligible = age >= 18print(is_eligible)print(type(is_eligible))


Output:
True
<class 'bool'>


A comparison produces a Boolean result in these ordinary built-in type examples.
11. Logical operators
Logical operators allow us to combine, negate and evaluate conditions.
Logical Operators
|
+-- and
|   +-- Both conditions must be truthy
|
+-- or
|   +-- At least one condition must be truthy
|
+-- not
    +-- Reverses the truth value


AND operator
For Boolean operands, and returns True only when both operands are True.
age = 21has_license = Trueprint(age >= 18 and has_license)


Output:
True


Truth table
A	B	A and B
False	False	False
False	True	False
True	False	False
True	True	True
OR operator
For Boolean operands, or returns True when at least one operand is True.
is_admin = Falseis_manager = Trueprint(is_admin or is_manager)


Output:
True


A	B	A or B
False	False	False
False	True	True
True	False	True
True	True	True
NOT operator
The not operator reverses the truth value of an expression.
is_logged_in = Falseprint(not is_logged_in)


Output:
True


A	not A
True	False
False	True
Interactive Boolean logic simulator
Experiment with logical operators
Operand ATrueFalse



Operand BTrueFalse




A and B

False

A or B

True

not A

False

not B

True

not (A and B)

True

not (A or B)

False


12. Truthiness and falsiness
Python does not require every condition to explicitly contain True, False or a comparison operator.

Objects can be evaluated in a Boolean context.
print(bool(100))print(bool(0))print(bool("Python"))print(bool(""))


Output:
True
False
True
False


Falsy objects
COMMON FALSY VALUES
===================

Falsy
|
+-- None
+-- False
|
+-- Numeric zero
|   +-- 0
|   +-- 0.0
|   +-- 0j
|
+-- Empty collections and sequences
    +-- ""
    +-- []
    +-- ()
    +-- {}
    +-- set()
    +-- range(0)


Most other ordinary built-in objects are truthy.
Examples
Value	Boolean evaluation
0	False
1	True
-10	True
0.0	False
"""Python"""	True
""""""	False
"""False"""	True
"""0"""	True
[]	False
[0]	True
{}	False
None	False
Important example
username = "Adhi"if username:    print("Username is available")


Output:
Username is available


Python evaluates the truthiness of the string.

This is commonly used to check whether a collection or string is empty.
numbers = []if not numbers:    print("The list is empty")


Output:
The list is empty


13. Internal working of truth-value testing
Python's truth-value testing follows this general mechanism.
        Object
           |
           v
  Does it define __bool__()?
           |
      +----+----+
      |         |
     Yes        No
      |         |
      v         v
   Call it    Does it define __len__()?
                |
           +----+----+
           |         |
          Yes        No
           |         |
           v         v
      Length == 0?  True
           |
      +----+----+
      |         |
     Yes        No
      |         |
      v         v
    False      True


For example, an empty list evaluates to False because its length is zero.

Advanced customization of __bool__() and __len__() will be studied during OOP.
14. Logical operators with non-Boolean objects
This is an important Python interview concept.

Unlike not, which returns a Boolean, and and or can return the actual operand objects.
AND operator
print(10 and 20)print(0 and 20)print(10 and 0)


Output:
20
0
0


Rule:
A and B
   |
   v
Is A truthy?
   |
+--+--+
|     |
No   Yes
|     |
v     v
A     Evaluate and return B


OR operator
print(10 or 20)print(0 or 20)print("" or "Python")


Output:
10
20
Python


Rule:
A or B
   |
   v
Is A truthy?
   |
+--+--+
|     |
Yes   No
|     |
v     v
A     Evaluate and return B


Practical application — Default values
username = ""display_name = username or "Guest"print(display_name)


Output:
Guest


However, this technique substitutes the default for every falsy value, including 0, not just None or an empty string. Use an explicit condition when those values are meaningful.
15. Short-circuit evaluation
Short-circuit evaluation means Python can avoid evaluating the second operand of a logical expression when the first operand is sufficient to determine the result.
Short-circuit AND
print(False and (10 / 0))


Output:
False


Python does not evaluate 10 / 0 because the first operand is already false.
False and (10 / 0)
  |
  v
First operand is False
  |
  v
Result is already determined
  |
  v
Skip second operand
  |
  v
Return False


Short-circuit OR
print(True or (10 / 0))


Output:
True


The second operand is not evaluated.
Practical application — Preventing errors
numerator = 10denominator = 0if denominator != 0 and numerator / denominator > 2:    print("Condition satisfied")


No division-by-zero error occurs.
Execution
denominator != 0
        |
        v
      False
        |
        v
Second expression is skipped
        |
        v
Condition is not satisfied


Short-circuit evaluation is useful for guarding unsafe operations, avoiding unnecessary computations and improving program efficiency.
16. Logical operator precedence
Python evaluates comparison operators before the logical operators below, in ordinary expressions.
Priority	Operator
1 — Highest	Parentheses
2	Comparison operators
3	not
4	and
5 — Lowest	or
This is a focused precedence table for Boolean expressions, not the entire Python operator precedence hierarchy.
Example
result = True or False and Falseprint(result)


Output:
True


Dry run
True or False and False
             |
             v
       False and False
             |
             v
           False

True or False
      |
      v
     True


Using parentheses
result = (True or False) and Falseprint(result)


Output:
False


Use parentheses when combining complicated conditions to make your intention clear.
17. De Morgan's laws
De Morgan's laws are useful for simplifying and reversing logical conditions.
LAW 1

not (A and B)

Equivalent to:

(not A) or (not B)


LAW 2

not (A or B)

Equivalent to:

(not A) and (not B)


Example
is_admin = Falseis_manager = Trueresult1 = not (is_admin or is_manager)result2 = not is_admin and not is_managerprint(result1)print(result2)


Output:
False
False


These laws apply to the truth values of the expressions and are useful in validation, filtering and algorithmic conditions.
18. Practical applications
A. Software engineering — Access control
is_authenticated = Truehas_permission = Falsecan_access = is_authenticated and has_permissionprint(can_access)


Output:
False


User requests access
        |
        v
Is user authenticated?
        |
        v
Does user have permission?
        |
        v
Allow only when both are True


B. DSA — Checking valid indices
numbers = [10, 20, 30]index = 2is_valid = 0 <= index < len(numbers)print(is_valid)


Output:
True


This checks whether an index is within the non-negative indexing range of the list.
C. AI/ML — Model prediction
probability = 0.87THRESHOLD = 0.5prediction = probability >= THRESHOLDprint(prediction)


Output:
True


A binary classifier may use a decision threshold to convert predicted probabilities into class predictions.
Input Data
    |
    v
Trained Model
    |
    v
Predicted Probability: 0.87
    |
    v
Probability >= Threshold?
    |
 +--+--+
 |     |
Yes    No
 |     |
 v     v
Class 1  Class 0


The appropriate threshold depends on the model, evaluation metrics and application requirements.
19. Common mistakes and debugging
Mistake	Explanation
Confusing = and ==	Assignment and equality are different
"Assuming ""False"" is falsy"	Non-empty strings are truthy
Assuming [0] is falsy	The list is non-empty
Assuming and always returns Boolean	It can return an operand
Assuming or always returns Boolean	It can return an operand
Ignoring short-circuit evaluation	Some expressions may never execute
Confusing and with or	Produces incorrect decision logic
Ignoring operator precedence	Conditions may be evaluated differently
Using is for value comparison	Use == for equality
Common interview trap
choice = 3if choice == 1 or 2:    print("Valid")


This prints Valid even though choice is 3.

Python interprets the condition as:
(choice == 1) or 2


Because 2 is truthy, the overall condition is truthy.

Correct approaches:
if choice == 1 or choice == 2:    print("Valid")


Or:
if choice in (1, 2):    print("Valid")


20. Time and space complexity
Operation	Time	Auxiliary space
Fixed-size numeric comparison	O(1)	O(1)
Boolean negation	O(1)*	O(1)*
Basic Boolean AND/OR	O(1)*	O(1)*
Fixed-size chained comparison	O(1)	O(1)
Membership search in a list	O(n) worst case	O(1)*
Membership search in a set	O(1) average	O(1)*
* Under standard assumptions about operand evaluation, hashing, comparison and truth-value testing. Arbitrary objects and expensive expressions can have different costs.
21. GitHub-ready revision notes
Suggested filename: 02_control_flow_and_boolean_expressions.md
CONTROL FLOW AND BOOLEAN EXPRESSIONS
====================================

1. CONTROL FLOW

   Determines the execution order of
   statements in a program.

   Major categories:
   - Sequential execution
   - Selection
   - Iteration
   - Control transfer

2. BOOLEAN EXPRESSIONS

   Expressions that evaluate to
   True or False.

3. COMPARISON OPERATORS

   ==  Equal to
   !=  Not equal to
   >   Greater than
   <   Less than
   >=  Greater than or equal to
   <=  Less than or equal to

4. LOGICAL OPERATORS

   and : Both operands must be truthy
         for a truthy result.

   or  : At least one operand must be
         truthy for a truthy result.

   not : Reverses the truth value.

5. TRUTHINESS

   Common falsy values:

   False, None, 0, 0.0, 0j,
   "", [], (), {}, set(), range(0)

6. OPERAND RETURN BEHAVIOUR

   A and B:
       Return A if A is falsy.
       Otherwise return B.

   A or B:
       Return A if A is truthy.
       Otherwise return B.

   not A:
       Return a Boolean.

7. SHORT-CIRCUIT EVALUATION

   and skips its second operand
   when the first operand is falsy.

   or skips its second operand
   when the first operand is truthy.

8. LOGICAL PRECEDENCE

   Comparisons > not > and > or

9. DE MORGAN'S LAWS

   not (A and B)
       Equivalent truth value to:
       (not A) or (not B)

   not (A or B)
       Equivalent truth value to:
       (not A) and (not B)

10. BEST PRACTICES

    - Use meaningful condition names.
    - Avoid unnecessary complexity.
    - Use parentheses for clarity.
    - Test boundary conditions.
    - Guard unsafe operations.
    - Distinguish equality and identity.


22. Independent coding exercises

  
Part 1: Boolean Logic Coding Exercises (1–15)


1. Check whether a number is greater than 100

python
num = 120
is_greater = num > 100
print(is_greater)  # True
Use code with caution.

2. Check whether a number is even using a Boolean expression

python
num = 24
is_even = (num % 2 == 0)
print(is_even)  # True
Use code with caution.

3. Check whether a person's age is between 18 and 60, inclusive

python
age = 25
is_valid_age = 18 <= age <= 60
print(is_valid_age)  # True
Use code with caution.

4. Check whether a string is empty

python
text = ""
is_empty = (text == "")  # Or: not bool(text)
print(is_empty)  # True
Use code with caution.

5. Check whether two numbers are equal

python
a, b = 15, 15
are_equal = (a == b)
print(are_equal)  # True
Use code with caution.

6. Check whether a number is divisible by both 3 and 5

python
num = 30
div_by_both = (num % 3 == 0) and (num % 5 == 0)
print(div_by_both)  # True
Use code with caution.

7. Check whether a number is divisible by either 3 or 5

python
num = 9
div_by_either = (num % 3 == 0) or (num % 5 == 0)
print(div_by_either)  # True
Use code with caution.

8. Check whether a student has marks ≥ 40 and attendance ≥ 75%

python
marks = 65
attendance = 80
is_eligible = (marks >= 40) and (attendance >= 75)
print(is_eligible)  # True
Use code with caution.

9. Check whether a number is outside the inclusive range 10–100

python
num = 105
is_outside = (num < 10) or (num > 100)  # Or: not (10 <= num <= 100)
print(is_outside)  # True
Use code with caution.

10. Check whether a list index is valid for non-negative indexing

python
items = ["a", "b", "c"]
index = 2
is_valid_index = 0 <= index < len(items)
print(is_valid_index)  # True
Use code with caution.

11. Implement an access condition using authentication, permission, and account status

python
is_authenticated = True
has_permission = True
is_account_active = True

can_access = is_authenticated and has_permission and is_account_active
print("Access Granted:", can_access)  # Access Granted: True
Use code with caution.

12. Validate whether a probability lies between 0 and 1

python
prob = 0.75
is_valid_prob = 0.0 <= prob <= 1.0
print(is_valid_prob)  # True
Use code with caution.

13. Classify a model prediction using a configurable threshold

python
THRESHOLD = 0.5
prediction_score = 0.82

is_positive_class = prediction_score >= THRESHOLD
print("Positive Class:", is_positive_class)  # Positive Class: True
Use code with caution.

14. Demonstrate short-circuit evaluation using a function that prints when called

python
def side_effect():
    print("Function was called!")
    return True

# 'and' stops at False; side_effect() is never executed
print("Test 1:", False and side_effect())

# 'or' stops at True; side_effect() is never executed
print("Test 2:", True or side_effect())
Use code with caution.
Output:
text
Test 1: False
Test 2: True
Use code with caution.

15. Verify both De Morgan's laws for every combination of Boolean operands

python
for a in (False, True):
    for b in (False, True):
        law1 = (not (a and b)) == ((not a) or (not b))
        law2 = (not (a or b)) == ((not a) and (not b))
        print(f"A={a}, B={b} -> Law 1: {law1}, Law 2: {law2}")
Use code with caution.
Output:
text
A=False, B=False -> Law 1: True, Law 2: True
A=False, B=True -> Law 1: True, Law 2: True
A=True, B=False -> Law 1: True, Law 2: True
A=True, B=True -> Law 1: True, Law 2: True
Use code with caution.

Part 2: Boolean Logic Assessment (Questions 1–15)


Question 1

• Code: print(bool(-10))
• Output: True
• Why: Any non-zero number (positive or negative) is truthy in Python.

Question 2

• Code: print(bool('False'))
• Output: True
• Why: 'False' is a non-empty string, and all non-empty strings evaluate to True.

Question 3

• Code: print(bool())
• Output: True
• Why: The list contains one element (0), so it is a non-empty container and evaluates to True.

Question 4

• Code: print(10 and 20)
• Output: 20
• Why: and returns the first falsy operand, or the last operand if all operands are truthy (10 is truthy, so it evaluates and returns 20).

Question 5

• Code: print(0 or 50)
• Output: 50
• Why: or returns the first truthy operand (0 is falsy, so it moves to 50 and returns it).

Question 6

• Code: print('' or 'Python')
• Output: Python
• Why: '' (empty string) is falsy, so or evaluates and returns 'Python'.

Question 7

• Code: print(not 100)
• Output: False
• Why: 100 is truthy, and not always inverts truthiness into a strict bool (False).

Question 8

• Code: print(True or False and False)
• Output: True
• Why: and has higher precedence than or, so it evaluates as True or (False and False) → True or False → True.

Question 9

• Code: print((True or False) and False)
• Output: False
• Why: Parentheses force (True or False) to evaluate first (True), followed by True and False → False.

Question 10

• Code: print(False and (10 / 0))
• Output: False
• Why: Short-circuit evaluation stops at False because False and anything is always False, so (10 / 0) is never evaluated and no ZeroDivisionError occurs.

Question 11

• Code: print(True or (10 / 0))
• Output: True
• Why: Short-circuit evaluation stops at True because True or anything is always True, skipping (10 / 0).

Question 12

• Code: print(10 < 20 < 30)
• Output: True
• Why: Python supports chained comparisons, evaluating 10 < 20 and 20 < 30 → True.

Question 13

• Code: print(not (True and False))
• Output: True
• Why: True and False is False, and not False is True.

Question 14

• Code: print([] or)
• Output: ``
• Why: (empty list) is falsy, so `or` returns the truthy list.

Question 15

• Code: print(5 and 0 or 10)
• Output: 10
• Why: and has higher precedence than or: (5 and 0) or 10 → 0 or 10 → 1

  
1. What is control flow?

Control flow is the order in which individual statements, instructions, or function calls in a program are executed or evaluated. By default, Python executes code sequentially from top to bottom unless altered by control structures.

2. What are the different types of control structures?

Python has three core types of control structures:
• Sequential: Executing statements line by line in order.
• Selection (Conditional): Branching execution paths based on conditions (if, elif, else, match/case).
• Iteration (Loops): Repeating blocks of code while a condition holds or across items (for, while, along with break, continue, pass).

3. What is a Boolean expression?

A Boolean expression is any expression that evaluates to a truth value (True or False), typically constructed using comparison operators (==, <, >=), membership/identity operators (in, is), or logical operators (and, or, not).

4. Explain the difference between and, or, and not.

• and: Returns the first falsy operand if one exists; otherwise returns the last operand (true only when both sides are truthy).
• or: Returns the first truthy operand if one exists; otherwise returns the last operand (true when at least one side is truthy).
• not: A unary operator that inverts the truthiness of its operand and always returns a strict bool (True or False).

Truthiness & Falsy Values


5. What is truthiness in Python?

Truthiness is Python's rule that every object—even non-Boolean objects like numbers, strings, and lists—has an inherent Boolean evaluation (True or False) when used in a conditional context (if, while) or passed to bool().

6. Which built-in values are considered falsy?

Python considers the following built-in values falsy (everything else is truthy):
• Constants: False, None
• Zero of any numeric type: 0, 0.0, 0j, Decimal(0), Fraction(0, 1)
• Empty sequences and collections: "" (empty string), () (empty tuple), [] (empty list), {} (empty dict), set(), range(0)

7. Why is the string "False" truthy?

In Python, a string's truthiness depends on its length, not its text content. Because "False" contains 5 characters (non-empty), bool("False") evaluates to True.

8. Why is [0] truthy?

A container's truthiness depends on whether it contains any elements, not the truthiness of the elements inside it. Because [0] has a length of 1, it is non-empty and therefore truthy.

Evaluation, Precedence & Laws


9. Do and and or always return Boolean values?

No. and and or return one of their actual operand values (the last evaluated operand), not necessarily True or False. Only not and comparison operators always return a strict bool.

10. Explain short-circuit evaluation.

Short-circuit evaluation means Python stops evaluating a logical expression as soon as the final outcome is guaranteed:
• In A and B, if A is falsy, B is never evaluated.
• In A or B, if A is truthy, B is never evaluated.

11. How can short-circuit evaluation prevent errors?

You can place a guard condition on the left side of and so the right side only executes when it is safe to do so—for example:
• Preventing division by zero: divisor != 0 and (total / divisor) > 5
• Preventing IndexError or AttributeError: items and items[0] == "admin"

12. What is logical operator precedence?

From highest to lowest priority, Python evaluates logical operators in this order:
1. not (highest)
2. and
3. or (lowest)
(Comparison operators like ==, <, in, and is all have higher precedence than not, and, and or.)

13. Explain De Morgan's laws.

De Morgan's laws describe how negation distributes over and and or when simplifying Boolean logic:
• not (A and B) is equivalent to (not A) or (not B)
• not (A or B) is equivalent to (not A) and (not B)

Dunder Methods, Applied Logic & Pitfalls


14. What is the role of __bool__()?

__bool__(self) is a special (dunder) method on custom classes that defines how instances convert to a Boolean when bool(obj) or if obj: is evaluated. It must return True or False.

15. What is the relationship between __len__() and truthiness?

When Python checks the truthiness of an object, it first looks for __bool__(). If __bool__() is not defined, Python falls back to calling __len__()—treating the object as True if __len__() > 0 and False if __len__() == 0.

16. How are Boolean expressions used in AI/ML?

• Thresholding & Classification: Converting continuous probability outputs into binary class labels (prob >= 0.5).
• Boolean Masking / Filtering: Selecting subsets of arrays or DataFrames (df[(df["age"] >= 18) & (df["active"])]).
• Early Stopping & Training Guards: Halting training loops when validation loss stops improving or checking not math.isnan(loss).

17. What is a chained comparison?

A chained comparison links multiple comparison operators together in a single expression, such as 0 <= x <= 1. Python evaluates it cleanly as (0 <= x) and (x <= 1) while evaluating the middle operand x only once.

18. What is the problem with x == 1 or 2?

Because == has higher precedence than or, Python parses x == 1 or 2 as (x == 1) or 2. If x == 1 is False, the expression evaluates False or 2, which returns 2 (a truthy value)—making the condition always truthy regardless of x. The correct form is x == 1 or x == 2 (or x in (1, 2))



                                                                                                                    Completion criteria
Lesson 2.1 — Competency tracker

0/11

[ ] Explain control flow and its categories
[ ] Understand sequential execution, selection and iteration
[ ] Understand Boolean expressions
[ ] Understand logical operators and truth tables
[ ] Identify truthy and falsy values
[ ] Explain operand-return behaviour of and/or
[ ] Understand short-circuit evaluation
[ ] Understand logical precedence
[ ] Understand De Morgan's laws
[ ] Complete independent coding exercises
[ ] Pass output-based assessment

  =========================================================================================================

  Lesson 2.2 — Conditional Statements in Python
ADHI | Topic 02 — Conditionals and Loops

Conditional statements allow a program to make decisions based on data, conditions and logical expressions. They are fundamental to developing programming logic and solving DSA problems independently.

What is a conditional statement?
A conditional statement is a control structure that determines whether a block of code should execute based on a condition.
Real-life analogy
Decision Making
|
+-- Is it raining?
    |
    +-- Yes --> Carry an umbrella
    |
    +-- No  --> Continue normally


Programming follows a similar principle.
is_raining = Trueif is_raining:    print("Carry an umbrella")


Output:
Carry an umbrella


Classification
PYTHON CONDITIONAL STATEMENTS
=============================

Conditional Statements
|
+-- Simple if
|
+-- if-else
|
+-- if-elif-else
|
+-- Nested if
|
+-- Independent if statements
|
+-- Conditional expressions
|
+-- Structural pattern matching
    +-- match-case


3. Simple if statement
The if statement executes a block of code only when its condition evaluates as truthy.
Syntax
if condition:    statement_1    statement_2


Syntax breakdown
if marks >= 40:
|      |      |
|      |      +-- Colon
|      |
|      +--------- Condition
|
+---------------- Keyword

    print("Pass")
    |
    +------------ Indented code block


Example
marks = 75if marks >= 40:    print("Student passed")print("Program completed")


Output:
Student passed
Program completed


Flowchart
          +---------+
          |  START  |
          +----+----+
               |
               v
        +--------------+
        | Condition ?  |
        +------+-------+
               |
       +-------+-------+
       |               |
      True            False
       |               |
       v               |
 +------------+        |
 | Execute if |        |
 |   block    |        |
 +------+-----+        |
        |              |
        +------+-------+
               |
               v
     Remaining statements
               |
               v
              END


Internal working
Statement: if marks >= 40:

Step 1: Resolve the name marks
        marks -> 75

Step 2: Evaluate the comparison
        75 >= 40

Step 3: Obtain the result
        True

Step 4: Evaluate its truth value

Step 5: Execute the indented block

Step 6: Continue after the if statement


Example when the condition is false
marks = 25if marks >= 40:    print("Student passed")print("Program completed")


Output:
Program completed


The if block is skipped, but the remaining program continues.
4. Indentation and code blocks
Unlike languages that commonly use curly braces to group statements, Python uses indentation to define blocks of code.
age = 21if age >= 18:    print("Eligible")    print("Application accepted")print("Thank you")


Block structure
Program
|
+-- age = 21
|
+-- if age >= 18:
|   |
|   +-- print("Eligible")
|   |
|   +-- print("Application accepted")
|
+-- print("Thank you")


The two indented statements belong to the conditional block.

The final statement is outside the block.
Incorrect indentation
age = 21if age >= 18:print("Eligible")


Error:
IndentationError: expected an indented block


Professional convention
PEP 8 recommends using four spaces for each indentation level.
if condition:    statement


Avoid mixing tabs and spaces. Inconsistent indentation can cause IndentationError or TabError.
Indentation levels
Level 0: No indentation

if condition:
    Level 1: Four spaces

    if another_condition:
        Level 2: Eight spaces

        if third_condition:
            Level 3: Twelve spaces


5. The if-else statement
The if-else statement allows a program to choose between two alternative blocks.
Syntax
if condition:    statements_if_trueelse:    statements_if_false


Flowchart
               START
                 |
                 v
          +--------------+
          | Condition ?  |
          +------+-------+
                 |
        +--------+--------+
        |                 |
       True              False
        |                 |
        v                 v
   +----------+      +-----------+
   | if block |      | else block|
   +----+-----+      +-----+-----+
        |                  |
        +--------+---------+
                 |
                 v
                END


Example — Even or odd
number = 15if number % 2 == 0:    print("Even number")else:    print("Odd number")


Output:
Odd number


Mathematical logic
An integer is even if its remainder after division by 2 is zero.
number = 15

15 % 2 = 1

1 == 0 --> False

Execute else block

Output: Odd number


Example — Positive or non-positive
number = -10if number > 0:    print("Positive")else:    print("Zero or negative")


Notice that else includes every remaining possibility.

It does not automatically mean negative because zero is also possible.
6. The if-elif-else ladder
When multiple mutually exclusive conditions must be evaluated, we use an if-elif-else ladder.

elif means else if.
Syntax
if condition_1:    block_1elif condition_2:    block_2elif condition_3:    block_3else:    default_block


Execution flow
                 START
                   |
                   v
            Condition 1 ?
              /       \
            Yes        No
             |          |
             v          v
          Block 1   Condition 2 ?
             |        /       \
             |      Yes        No
             |       |          |
             |       v          v
             |    Block 2   Condition 3 ?
             |       |        /       \
             |       |      Yes        No
             |       |       |          |
             |       |       v          v
             |       |    Block 3   Else block
             |       |       |          |
             +-------+-------+----------+
                             |
                             v
                            END


Example — Student grading system
marks = 78if marks >= 90:    grade = "A+"elif marks >= 80:    grade = "A"elif marks >= 70:    grade = "B"elif marks >= 60:    grade = "C"elif marks >= 40:    grade = "D"else:    grade = "Fail"print(grade)


Output:
B


Dry run
Condition	Result	Action
78 >= 90	False	Continue
78 >= 80	False	Continue
78 >= 70	True	Assign B
78 >= 60	Not evaluated	Skip
78 >= 40	Not evaluated	Skip
else	Not executed	Skip
Important: Once a condition succeeds, the remaining branches in that ladder are skipped.

Interactive grading dry run:
   Student marks
50

0
40
70
100




marks >= 90

False
marks >= 80

False
marks >= 70

False
marks >= 60

False
marks >= 40

Executed
else

Skipped
Final grade
D                               
  7. Importance of condition ordering
The order of conditions in an if-elif-else ladder matters.
Incorrect approach
marks = 95if marks >= 40:    print("D")elif marks >= 60:    print("C")elif marks >= 70:    print("B")elif marks >= 90:    print("A+")


Output:
D


Although the student obtained 95 marks, the first condition is already true.
Incorrect execution

marks = 95if marks >= 40:    print("D")elif marks >= 60:    print("C")elif marks >= 70:    print("B")elif marks >= 90:    print("A+")


Output:
D


Although the student obtained 95 marks, the first condition is already true.
Incorrect execution
marks = 95
    |
    v
marks >= 40 ?
    |
   True
    |
    v
Print D
    |
    v
Exit ladder

Remaining conditions are skipped.


Correct approach
marks = 95if marks >= 90:    print("A+")elif marks >= 70:    print("B")elif marks >= 60:    print("C")elif marks >= 40:    print("D")else:    print("Fail")


Output:
A+


When thresholds overlap, check the conditions in an order that preserves the intended priority.

This is particularly important in classification algorithms, discount systems, pricing rules and eligibility validation.
8. Multiple independent if statements
Multiple independent if statements are evaluated separately.
Example
number = 15if number > 0:    print("Positive")if number % 3 == 0:    print("Divisible by 3")if number % 5 == 0:    print("Divisible by 5")


Output:
Positive
Divisible by 3
Divisible by 5


All three conditions are evaluated independently.
Comparison with elif
number = 15if number > 0:    print("Positive")elif number % 3 == 0:    print("Divisible by 3")elif number % 5 == 0:    print("Divisible by 5")


Output:
Positive


Internal execution comparison
INDEPENDENT IF STATEMENTS
=========================

Check condition 1
        |
Execute if true
        |
        v
Check condition 2
        |
Execute if true
        |
        v
Check condition 3
        |
Execute if true
        |
        v
       END


IF-ELIF LADDER
===============

Check condition 1
        |
   +----+----+
   |         |
  True      False
   |         |
Execute   Check condition 2
   |         |
   |    Continue as needed
   |         |
   +----+----+
        |
       END


Independent if	if-elif-else
Every condition is evaluated if execution reaches it	Conditions checked until the first truthy result
Multiple blocks may execute	At most one branch executes
Used for independent rules	Used for mutually exclusive decisions
Suitable for multiple validations	Suitable for classification
9. Nested conditional statements
A nested conditional statement is a conditional statement inside another conditional statement.
Syntax
if condition_1:    if condition_2:        statements    else:        alternative_statementselse:    other_statements


Example — Driving eligibility
age = 21has_license = Trueif age >= 18:    if has_license:        print("Eligible to drive")    else:        print("Driving license required")else:    print("Minimum age requirement not met")


Output:
Eligible to drive


This is a simplified programming example, not a complete legal eligibility check.
Flowchart
                  START
                    |
                    v
               Age >= 18?
                /      \
              Yes       No
               |         |
               v         v
        Has license?   Age requirement
          /     \        not met
        Yes      No        |
         |        |        |
         v        v        |
      Eligible  License   |
                required   |
         |        |        |
         +--------+--------+
                  |
                  v
                 END


Dry run
Variable	Value
age	21
has_license	True
Step 1: age >= 18
        True

Step 2: Enter outer if block

Step 3: has_license
        True

Step 4: Enter inner if block

Step 5: Print "Eligible to drive"


Nested conditionals vs logical operators
The following code:
if age >= 18:    if has_license:        print("Eligible")


Can be simplified to:
if age >= 18 and has_license:    print("Eligible")


However, nested conditions are useful when you need different messages or actions for different failure reasons.
Best practice
Avoid unnecessarily deep nesting.
Excessive Nesting
=================

if condition_1:
    if condition_2:
        if condition_3:
            if condition_4:
                execute_task()


Problems:
    - Difficult to read
    - Difficult to debug
    - Difficult to maintain
    - More complicated execution paths


10. Combining multiple conditions
Comparison and logical operators allow us to express more complicated decisions.
Using and
marks = 85attendance = 80if marks >= 40 and attendance >= 75:    print("Eligible")else:    print("Not eligible")


Both requirements must be satisfied.
Using or
is_admin = Falseis_manager = Trueif is_admin or is_manager:    print("Access granted")


At least one requirement must be satisfied.
Using not
is_blocked = Falseif not is_blocked:    print("Account accessible")


Combining operators
is_authenticated = Trueis_admin = Falsehas_permission = Trueif is_authenticated and (is_admin or has_permission):    print("Access granted")else:    print("Access denied")


Internal logic
Access granted when:

Authenticated
      AND
+---------------------+
| Admin OR Permission |
+---------------------+

Evaluation:

True AND (False OR True)

True AND True

True


Parentheses improve readability and prevent unintended logical interpretations.
11. Chained comparisons
Python allows multiple comparison operators to be combined into a single expression.
Traditional approach
age = 25if age >= 18 and age <= 60:    print("Within age range")


Pythonic approach
if 18 <= age <= 60:    print("Within age range")


Output:
Within age range


Diagram
18 <= age <= 60

Number line:

18                 25                 60
|------------------●------------------|
                 age

Both boundaries are inclusive.


Comparison examples
Expression	Meaning
0 <= x <= 100	Between 0 and 100 inclusive
0 < x < 100	Strictly between 0 and 100
0 <= x < 100	Includes 0, excludes 100
a < b < c	Both comparisons must succeed
a == b == c	All three compare equally
Internal working
Expression:

a < b < c

Conceptually:

(a < b) and (b < c)

Important:
Python evaluates the middle expression
only once in a chained comparison.


For variables such as a, b and c, the distinction is usually insignificant. It matters when the middle expression involves an expensive computation or a function call.
12. Boundary conditions
Boundary conditions represent the values at which a program's behaviour changes.

They are extremely important for coding interviews and software testing.

Consider:
if marks >= 40:    print("Pass")else:    print("Fail")


Boundary diagram
Marks:

          Fail             Pass
<---------------------|-------------------->
                      40

39 --> Fail
40 --> Pass
41 --> Pass


Boundary test cases
Input	Expected output
0	Fail
39	Fail
40	Pass
41	Pass
100	Pass
But what about invalid marks?
-1
101
-500


The previous implementation does not reject those values.
Improved implementation
marks = 101if not 0 <= marks <= 100:    print("Invalid marks")elif marks >= 40:    print("Pass")else:    print("Fail")


Output:
Invalid marks


Validation-first approach
Input
  |
  v
Validate input
  |
  +-- Invalid --> Report error
  |
  +-- Valid
        |
        v
    Apply business logic
        |
        v
    Produce result


Professional programming principle: Validate input before applying business logic.
13. Conditional expression — Ternary operator
Python supports a compact expression for selecting one of two values based on a condition.
Syntax
value_if_true if condition else value_if_false


Traditional statement
number = 10if number % 2 == 0:    result = "Even"else:    result = "Odd"


Conditional expression
number = 10result = "Even" if number % 2 == 0 else "Odd"print(result)


Output:
Even


Syntax diagram
result = "Even" if number % 2 == 0 else "Odd"
            |             |              |
            |             |              |
       True value      Condition     False value


Execution order
          Evaluate condition
                  |
          +-------+-------+
          |               |
         True            False
          |               |
          v               v
   Evaluate true     Evaluate false
     expression        expression
          |               |
          +-------+-------+
                  |
                  v
             Return value


Only the selected value expression is evaluated.
Finding the larger of two numbers
a = 10b = 25largest = a if a >= b else bprint(largest)


Output:
25


Practical AI/ML example
probability = 0.82threshold = 0.5prediction = 1 if probability >= threshold else 0print(prediction)


Output:
1


Nested conditional expressions
number = 0result = (    "Positive" if number > 0    else "Negative" if number < 0    else "Zero")print(result)


Output:
Zero


Although valid, nested conditional expressions can become difficult to understand.

Prefer an ordinary if-elif-else ladder for complicated decision-making.
14. Guard clauses
A guard clause handles invalid or exceptional conditions early, avoiding unnecessarily nested code.

This is a useful software engineering technique.
Without guard clauses
def calculate_average(total, count):    if count > 0:        if total >= 0:            return total / count        else:            return "Invalid total"    else:        return "Invalid count"


With guard clauses
def calculate_average(total, count):    if count <= 0:        return "Invalid count"    if total < 0:        return "Invalid total"    return total / count


Architecture comparison
WITHOUT GUARD CLAUSES
=====================

Function
|
+-- Valid count?
    |
    +-- Valid total?
        |
        +-- Main calculation


WITH GUARD CLAUSES
==================

Function
|
+-- Invalid count?
|   +-- Return early
|
+-- Invalid total?
|   +-- Return early
|
+-- Main calculation


Advantages include reduced nesting, clearer validation logic, easier debugging and improved readability.

We will revisit guard clauses and proper exception-based error handling during functions and software engineering.
15. Empty conditional blocks and pass
Python does not permit a completely empty conditional body.
Incorrect
if True:


This produces an indentation-related syntax error.
Correct
if True:    pass


pass is a null statement. It performs no action.
Use case
is_feature_enabled = Falseif is_feature_enabled:    pass  # Implementation planned for laterelse:    print("Feature disabled")


Output:
Feature disabled


We will also cover pass when studying loop control statements.
16. Internal working of conditional statements
At a conceptual level, conditional execution involves evaluating a condition and choosing the appropriate execution path.
Python Source Code
        |
        v
Parsing and syntax validation
        |
        v
Compilation in CPython
        |
        v
Python bytecode
        |
        v
Evaluate conditional expression
        |
        v
Determine truth value
        |
   +----+----+
   |         |
  True      False
   |         |
   v         v
Selected   Alternative
branch       branch
   |         |
   +----+----+
        |
        v
Continue program execution


CPython uses conditional control-flow instructions when executing compiled code. The exact bytecode instructions can differ across Python versions.
Optional experiment — Disassembling code
import disdef check_number(number):    if number > 0:        return "Positive"    return "Non-positive"dis.dis(check_number)


This allows you to inspect CPython's bytecode instructions.

Priority: OPTIONAL. Understanding conditional execution is essential; memorizing version-specific bytecode instructions is not necessary for our current career goals.
17. Time and space complexity
Conditional statements do not inherently have one fixed complexity. Their cost depends on the expressions being evaluated and the statements being executed.
Example 1 — Constant-time decision
a = 10b = 20if a > b:    print(a)else:    print(b)


Under ordinary fixed-size arithmetic and output assumptions:
- Time complexity: O(1)
- Auxiliary space complexity: O(1)
Example 2 — Multiple conditions
if x == 10:    print("A")elif x == 20:    print("B")elif x == 30:    print("C")else:    print("D")


For a fixed number of constant-time conditions, the overall time complexity is O(1).

If a ladder contains \(k\) constant-time conditions, its worst-case evaluation cost is O(k).
Example 3 — Expensive condition
if target in numbers:    print("Found")


If numbers is a list containing \(n\) elements, membership testing has worst-case time complexity O(n).

If numbers is a set, membership testing is typically O(1) on average under ordinary hashing assumptions.
Conditional complexity summary
Operation	Time complexity
Fixed-size numeric comparison	O(1)
Fixed number of simple conditions	O(1)
Evaluating k simple independent conditions	O(k)
Ladder with k simple conditions	O(k) worst case
List membership condition	O(n) worst case
Set membership condition	O(1) average
Condition involving a function	Depends on function complexity
18. DSA applications
A. Finding the largest of three numbers
a = 10b = 35c = 20if a >= b and a >= c:    largest = aelif b >= a and b >= c:    largest = belse:    largest = cprint(largest)


Output:
35


Time complexity: O(1).

Auxiliary space complexity: O(1).
B. Array index validation
numbers = [10, 20, 30, 40]index = 5if 0 <= index < len(numbers):    print(numbers[index])else:    print("Invalid index")


Output:
Invalid index


This application deliberately accepts only non-negative indices, although Python also supports valid negative indexing.
C. Binary search decision logic
if numbers[mid] == target:    return midelif numbers[mid] < target:    low = mid + 1else:    high = mid - 1


Decision structure
           Compare middle element
                     |
       +-------------+-------------+
       |             |             |
     Equal         Smaller       Greater
       |             |             |
       v             v             v
    Found         Search        Search
                  right          left


This is only the decision-making portion of binary search. We will implement the complete algorithm during DSA.
D. Updating a maximum value
largest = 10current_number = 25if current_number > largest:    largest = current_number


This logic is fundamental to array traversal, selection algorithms and tracking maximum or minimum values.
19. Software engineering applications
A. Input validation
password = "Python123"if len(password) < 8:    print("Password too short")else:    print("Length requirement satisfied")


This checks only password length, not overall password security.
B. Banking transaction validation
balance = 5000withdrawal = 2000if withdrawal <= 0:    print("Invalid amount")elif withdrawal > balance:    print("Insufficient balance")else:    balance -= withdrawal    print("Withdrawal successful")print("Remaining balance:", balance)


Output:
Withdrawal successful
Remaining balance: 3000


Decision architecture
Withdrawal Request
        |
        v
Is amount positive?
        |
   +----+----+
   |         |
  No        Yes
   |         |
 Reject      v
       Sufficient balance?
             |
        +----+----+
        |         |
       No        Yes
        |         |
      Reject   Deduct amount
                  |
                  v
               Success


C. HTTP response handling
status_code = 404if 200 <= status_code < 300:    print("Request successful")elif status_code == 404:    print("Resource not found")elif 400 <= status_code < 500:    print("Client error")elif 500 <= status_code < 600:    print("Server error")else:    print("Other status")


Conditional logic is widely used in backend engineering, APIs and error handling.
20. AI/ML applications
A. Binary classification
probability = 0.72THRESHOLD = 0.5if probability >= THRESHOLD:    prediction = 1else:    prediction = 0


B. ReLU activation function
ReLU stands for Rectified Linear Unit.

Its mathematical definition is:
\[
f(x)=\max(0,x)
\]

Using a conditional statement:
def relu(x):    if x > 0:        return x    else:        return 0

  GitHub-ready diagram
ReLU Activation
===============

Input x
   |
   v
Is x > 0?
   |
+--+--+
|     |
Yes   No
|     |
v     v
x     0


Examples:

Input     Output
-----     ------
 -5         0
 -1         0
  0         0
  2         2
  5         5


Actual deep-learning implementations generally use optimized tensor operations instead of executing a Python conditional separately for each element.
C. Decision tree intuition
temperature = 35humidity = 80if temperature > 30:    if humidity > 70:        prediction = "Hot and humid"    else:        prediction = "Hot and dry"else:    prediction = "Moderate"


Decision tree representation
             Temperature > 30?
                /         \
              Yes          No
               |            |
               v            v
         Humidity > 70?   Moderate
            /       \
          Yes        No
           |          |
           v          v
      Hot and      Hot and
       humid         dry


Machine learning decision trees learn split conditions from training data. This hand-written example demonstrates only the decision structure.
21. Common mistakes and debugging
Mistake	Consequence
Missing colon	SyntaxError
Incorrect indentation	IndentationError
Mixing tabs and spaces inconsistently	TabError
Using = instead of == in a condition	SyntaxError
Incorrect elif order	Wrong classification
Using independent if instead of elif	Multiple unintended executions
Using and instead of or	Incorrect decision logic
Missing equality at a boundary	Off-by-one logical error
Excessively nested conditions	Poor maintainability
Using is for numeric comparison	Unreliable identity-based logic
Ignoring invalid input	Unexpected behaviour
Using unnecessary == True checks	Reduced readability
Mistake 1 — Assignment instead of comparison
Incorrect:
if number = 10:    print("Ten")


Correct:
if number == 10:    print("Ten")


Mistake 2 — Incorrect boundary
if marks > 40:    print("Pass")


If the requirement is that 40 itself should pass, the condition must be:
if marks >= 40:    print("Pass")


Mistake 3 — Redundant Boolean comparison
is_active = Trueif is_active == True:    print("Active")


Usually preferable:
if is_active:    print("Active")


Mistake 4 — Missing logical comparison
Incorrect:
if choice == 1 or 2:    print("Valid")


Correct:
if choice == 1 or choice == 2:    print("Valid")


Pythonic alternative:
if choice in (1, 2):    print("Valid")


22. GitHub-ready technical revision notes
Suggested filename: 03_conditional_statements.md
PYTHON CONDITIONAL STATEMENTS
==============================

1. SIMPLE IF

   if condition:
       statements

   Executes the block when the condition
   evaluates as truthy.


2. IF-ELSE

   if condition:
       true_block
   else:
       false_block

   Selects one of two alternatives.


3. IF-ELIF-ELSE

   if condition_1:
       block_1
   elif condition_2:
       block_2
   else:
       default_block

   Executes at most one branch.
   Conditions are checked in order.


4. INDEPENDENT IF STATEMENTS

   if condition_1:
       block_1

   if condition_2:
       block_2

   Multiple blocks may execute.


5. NESTED IF

   if condition_1:
       if condition_2:
           statements

   Used for dependent decisions.


6. CONDITIONAL EXPRESSION

   result = a if condition else b

   Selects one of two values.


7. CHAINED COMPARISON

   0 <= marks <= 100

   Combines multiple comparisons.


8. BOUNDARY CONDITIONS

   Test values immediately before,
   at, and after a decision boundary.


9. GUARD CLAUSES

   Handle invalid conditions early.

   Reduce unnecessary nesting.


10. PASS

    A null statement that performs
    no action.


11. COMPLEXITY

    Depends on:
    - Condition evaluation cost
    - Number of conditions
    - Executed branch cost


BEST PRACTICES
----------------------------------

- Use four spaces for indentation.

- Order overlapping conditions correctly.

- Validate input before business logic.

- Test all decision paths.

- Avoid unnecessary nesting.

- Use descriptive Boolean names.

- Prefer readable conditions.

- Test boundary values.

- Use == for value equality.

- Use conditional expressions only
  when they improve readability.


23. Independent coding exercises
  24. Output-based competency assessment

  
Part 1: Conditional Exercises (1–30)


Level 1 — Beginner


1. Positive, negative, or zero

python
num = -5
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
Use code with caution.

2. Even or odd

python
num = 7
print("Even" if num % 2 == 0 else "Odd")
Use code with caution.

3. Largest of two numbers

python
a, b = 15, 22
print(a if a >= b else b)
Use code with caution.

4. Largest of three numbers

python
a, b, c = 12, 45, 30
if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)
Use code with caution.

5. Smallest of three numbers

python
a, b, c = 12, 45, 30
if a <= b and a <= c:
    print(a)
elif b <= a and b <= c:
    print(b)
else:
    print(c)
Use code with caution.

6. Divisible by 5 and 11

python
num = 55
if num % 5 == 0 and num % 11 == 0:
    print("Divisible by both 5 and 11")
else:
    print("Not divisible by both")
Use code with caution.

7. Vowel or consonant (with single English letter validation)

python
ch = "E"
if len(ch) == 1 and ch.isalpha() and ch.isascii():
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Invalid input: enter a single English letter")
Use code with caution.

8. Leap year check

python
year = 2024
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")
Use code with caution.

9. Student pass or fail

python
marks = 42
print("Pass" if marks >= 40 else "Fail")
Use code with caution.

10. Valid triangle check

python
a, b, c = 3, 4, 5
if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
    print("Valid Triangle")
else:
    print("Invalid Triangle")
Use code with caution.

Level 2 — Intermediate


11. Grading system with input validation

python
marks = 84
if not (0 <= marks <= 100):
    print("Invalid marks")
elif marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F")
Use code with caution.

12. Classify a valid triangle

python
a, b, c = 5, 5, 8
if a + b <= c or a + c <= b or b + c <= a:
    print("Invalid Triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")
Use code with caution.

13. Calculator using if-elif-else

python
a, b, op = 10, 5, "/"
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print("Error: Division by zero" if b == 0 else a / b)
else:
    print("Invalid operator")
Use code with caution.

14. Character classification

python
ch = "@"
if len(ch) != 1:
    print("Enter a single character")
elif ch.isupper():
    print("Uppercase letter")
elif ch.islower():
    print("Lowercase letter")
elif ch.isdigit():
    print("Digit")
else:
    print("Special character")
Use code with caution.

15. Discount based on purchase amount

python
amount = 2500
if amount >= 5000:
    discount = 0.20
elif amount >= 2000:
    discount = 0.10
elif amount >= 1000:
    discount = 0.05
else:
    discount = 0.0

final_price = amount * (1 - discount)
print("Final Price:", final_price)
Use code with caution.

16. Piecewise electricity bill calculator

python
units = 260
if units <= 100:
    bill = units * 1.5
elif units <= 200:
    bill = (100 * 1.5) + (units - 100) * 2.5
elif units <= 300:
    bill = (100 * 1.5) + (100 * 2.5) + (units - 200) * 4.0
else:
    bill = (100 * 1.5) + (100 * 2.5) + (100 * 4.0) + (units - 300) * 6.0

print("Total Bill:", bill)
Use code with caution.

17. Days in a given month and year

python
month, year = 2, 2024
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if month in (1, 3, 5, 7, 8, 10, 12):
    print(31)
elif month in (4, 6, 9, 11):
    print(30)
elif month == 2:
    print(29 if is_leap else 28)
else:
    print("Invalid month")
Use code with caution.

18. Sort three numbers without sort() or sorted()

python
a, b, c = 30, 10, 20
if a > b:
    a, b = b, a
if a > c:
    a, c = c, a
if b > c:
    b, c = c, b

print("Sorted:", a, b, c)  # 10 20 30
Use code with caution.

19. Median of three numbers

python
a, b, c = 25, 10, 18
if (b <= a <= c) or (c <= a <= b):
    median = a
elif (a <= b <= c) or (c <= b <= a):
    median = b
else:
    median = c

print("Median:", median)  # 18
Use code with caution.

20. Validate a date using day, month, and year

python
day, month, year = 29, 2, 2023
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if year < 1 or not (1 <= month <= 12):
    valid = False
elif month in (1, 3, 5, 7, 8, 10, 12):
    valid = 1 <= day <= 31
elif month in (4, 6, 9, 11):
    valid = 1 <= day <= 30
else:
    valid = 1 <= day <= (29 if is_leap else 28)

print("Valid Date" if valid else "Invalid Date")
Use code with caution.

Level 3 — Practical Applications


21. ATM withdrawal simulation

python
balance = 10000
withdraw = 2500

if withdraw <= 0:
    print("Invalid amount")
elif withdraw % 100 != 0:
    print("Amount must be a multiple of 100")
elif withdraw > balance:
    print("Insufficient balance")
else:
    balance -= withdraw
    print("Withdrawal successful. Remaining balance:", balance)
Use code with caution.

22. Student scholarship eligibility system

python
cgpa = 8.7
family_income = 250000
attendance = 82

if cgpa >= 8.5 and family_income <= 300000 and attendance >= 75:
    print("Eligible for 100% Scholarship")
elif cgpa >= 7.5 and family_income <= 500000 and attendance >= 75:
    print("Eligible for 50% Scholarship")
else:
    print("Not Eligible")
Use code with caution.

23. Username and password validation

python
username = "dev_user1"
password = "Password@123"

if len(username) < 5 or " " in username:
    print("Invalid username")
elif len(password) < 8 or password.isalpha() or password.isdigit():
    print("Weak password: use at least 8 chars with letters and digits")
else:
    print("Credentials valid")
Use code with caution.

24. Fictional progressive income tax calculator

python
income = 950000
if income <= 300000:
    tax = 0
elif income <= 600000:
    tax = (income - 300000) * 0.05
elif income <= 900000:
    tax = 15000 + (income - 600000) * 0.10
else:
    tax = 45000 + (income - 900000) * 0.15

print("Income Tax:", tax)
Use code with caution.

25. Shopping bill calculator with multiple discount conditions

python
subtotal = 4200
is_member = True
coupon = "SAVE10"

discount = 0.0
if subtotal >= 3000:
    discount += 0.10
if is_member:
    discount += 0.05
if coupon == "SAVE10":
    discount += 0.10

final_bill = subtotal * (1 - min(discount, 0.30))  # Cap total discount at 30%
print("Final Bill:", final_bill)
Use code with caution.

26. ReLU activation function

python
x = -3.4
relu = x if x > 0 else 0.0
print("ReLU output:", relu)
Use code with caution.

27. Binary classification threshold with probability validation

python
prob = 0.68
threshold = 0.5

if not (0.0 <= prob <= 1.0):
    print("Error: Probability must be between 0 and 1")
else:
    label = 1 if prob >= threshold else 0
    print("Predicted Class:", label)
Use code with caution.

28. Rule-based student performance recommendation system

python
score = 52
attendance = 68

if score >= 85 and attendance >= 85:
    print("Recommendation: Advance to honors track")
elif score < 50 and attendance < 75:
    print("Recommendation: Mandatory remedial classes and attendance counseling")
elif score < 50:
    print("Recommendation: Extra tutoring sessions")
elif attendance < 75:
    print("Recommendation: Improve class attendance")
else:
    print("Recommendation: Maintain current study plan")
Use code with caution.

29. Shipping-cost calculator based on weight and delivery distance

python
weight_kg = 4.5
distance_km = 120

if weight_kg <= 0 or distance_km <= 0:
    print("Invalid weight or distance")
else:
    base_cost = 50 if weight_kg <= 2 else 100 if weight_kg <= 5 else 200
    distance_surcharge = 0 if distance_km <= 50 else 50 if distance_km <= 200 else 120
    print("Total Shipping Cost:", base_cost + distance_surcharge)
Use code with caution.

30. Refactor deeply nested conditionals using guard clauses

python
def process_order(user_active: bool, stock: int, payment_ok: bool) -> str:
    if not user_active:
        return "Rejected: Inactive user"
    if stock <= 0:
        return "Rejected: Out of stock"
    if not payment_ok:
        return "Rejected: Payment failed"
    return "Order confirmed"

print(process_order(True, 5, True))
Use code with caution.

Part 2: Conditional Statements Assessment (Questions 1–12)


Question 1
x = 10

if x > 5:
    print('A')
if x > 8:
    print('B')
else:
    print('C')
• Output:text
A
B
Use code with caution.
• Why: Two independent if statements are evaluated sequentially; both 10 > 5 and 10 > 8 are True.

Question 2
x = 10

if x > 5:
    print('A')
elif x > 8:
    print('B')
else:
    print('C')
• Output: A
• Why: In an if-elif-else chain, once if x > 5 matches, Python executes its block and skips all remaining elif/else branches.

Question 3
marks = 95

if marks >= 40:
    print('Pass')
elif marks >= 90:
    print('Excellent')
• Output: Pass
• Logical Issue: Branch ordering bug (unreachable branch). Because marks >= 40 comes first and matches 95, elif marks >= 90 is never reached for any score >= 90. The stricter condition (marks >= 90) must be placed first.

Question 4
x = 0

if x:
    print('A')
else:
    print('B')
• Output: B
• Why: 0 is falsy in Python, so if x: evaluates to False and runs the else branch.

Question 5
x = 10

if 5 < x < 15:
    print('Inside')
else:
    print('Outside')
• Output: Inside
• Why: Chained comparison 5 < 10 < 15 evaluates to True.

Question 6
x = 20
y = 10

result = x if x < y else y
print(result)
• Output: 10
• Why: x < y (20 < 10) is False, so the ternary expression evaluates to y (10).

Question 7
x = 5

if x > 0:
    if x % 2 == 0:
        print('A')
    else:
        print('B')
else:
    print('C')
• Output: B
• Why: Outer x > 0 (5 > 0) is True; inner 5 % 2 == 0 is False, so the inner else prints B.

Question 8
x = 3

if x == 1 or 2:
    print('Valid')
else:
    print('Invalid')
• Output: Valid
• Why: Python parses x == 1 or 2 as (x == 1) or 2. Since 3 == 1 is False, it evaluates False or 2 → 2 (truthy), making the condition always enter the if block.

Question 9
x = 40

if x > 40:
    print('Pass')
else:
    print('Fail')
• Output: Fail
• Why: 40 > 40 is strictly False (> instead of >=), so execution jumps to else.

Question 10
x = 0

if x != 0 and 10 / x > 2:
    print('A')
else:
    print('B')
• Output: B (No error occurs)
• Why: Short-circuit evaluation sees x != 0 is False and immediately stops before evaluating 10 / x > 2, preventing a ZeroDivisionError.

Question 11
x = 15

if x % 3 == 0:
    print('Three')
if x % 5 == 0:
    print('Five')
• Output:text
Three
Five
Use code with caution.
• Why: Two separate if blocks run independently; 15 is divisible by both 3 and 5.

Question 12
value = 0
result = 'Positive' if value > 0 else 'Negative' if value < 0 else 'Zero'
print(result)
• Output: Zero
• Why: Chained ternary evaluates value > 0 (False), then value < 0 (False), falling through to 'Zero'.

  Interview question bank:
  

1. What is a conditional statement?

A conditional statement is a control structure that executes different blocks of code depending on whether a Boolean condition evaluates to True or False.

2. Explain the syntax of an if statement.

An if statement starts with the if keyword, followed by a condition expression, a colon (:), and an indented block of code (typically 4 spaces):
python
if condition:
    # indented block runs if condition is truthy
    statement
Use code with caution.

3. Differentiate if and if-else.

• if: Executes a block only when the condition is truthy; if falsy, it does nothing and moves on.
• if-else: Guarantees a two-way choice—runs the if block when truthy, and runs the else fallback block when falsy.

4. What is an if-elif-else ladder?

An if-elif-else ladder tests multiple mutually exclusive conditions sequentially from top to bottom. Python executes the block belonging to the first truthy condition and skips the rest (falling back to else if none match).

7. What is a nested conditional statement?

A nested conditional statement is an if, elif, or else block placed inside another conditional block to check secondary conditions only after an outer condition holds true.

16. What is the purpose of pass?

pass is a null (no-operation) statement used as a syntactic placeholder where Python grammar requires an indented block (such as an empty if branch or stub function) without executing any action.

Essential


5. Can multiple elif blocks execute in one ladder evaluation?

No. In a single if-elif-else ladder, at most one branch ever executes; as soon as one condition evaluates to truthy, all subsequent elif and else blocks are skipped.

6. Differentiate independent if statements and elif.

• Independent if statements: Every if condition is evaluated separately, so multiple blocks can execute if more than one condition is true.
• elif: Part of a single mutually exclusive chain; once a prior if or elif matches, remaining elif branches are never evaluated.

8. Why is condition ordering important?

In an if-elif-else ladder, broader conditions placed before narrower ones will shadow the narrower conditions and make them unreachable (e.g., checking marks >= 40 before marks >= 90 prevents 95 from ever reaching the >= 90 branch). Specific/stricter conditions must come first.

9. What is a conditional expression?

A conditional expression (ternary operator) evaluates a condition inline and returns one of two values in a single expression:
python
result = value_if_true if condition else value_if_false
Use code with caution.

14. What is boundary-value testing?

Boundary-value testing is the practice of testing inputs right on, just below, and just above decision thresholds (e.g., testing 39, 40, and 41 when pass mark is >= 40) to catch off-by-one bugs (> vs >=).

15. How does indentation affect execution?

Python uses indentation (whitespace at the start of a line) instead of curly braces {} to define block boundaries. Statements at the same indentation level belong to the same control block, and inconsistent indentation raises an IndentationError.

Intermediate


10. Does Python evaluate both branches of a conditional expression?

No. Python evaluates the condition first, then evaluates only the chosen branch (value_if_true or value_if_false). The unchosen branch is skipped, preventing unnecessary computation or errors.

11. What are chained comparisons?

Chained comparisons combine multiple comparison operators into one readable expression (e.g., 18 <= age <= 60), which Python evaluates as (18 <= age) and (age <= 60) without evaluating the middle operand twice.

12. What is a guard clause?

A guard clause is an early-exit conditional check placed at the top of a function (e.g., if not is_valid: return) to reject edge cases or invalid inputs immediately instead of wrapping the main logic inside deep if-else blocks.

13. Why is excessive nesting discouraged?

Deeply nested conditionals ("arrow code") increase cyclomatic complexity, hurt readability, make execution paths harder to trace, and increase the risk of logic bugs during maintenance.

17. How does short-circuit evaluation affect conditional statements?

In compound if conditions using and or or, Python stops evaluating as soon as the outcome is determined—allowing safe guard patterns like if items and items == "target": without raising an IndexError when items is empty.

18. What is the complexity of a conditional ladder?

An if-elif-else ladder with n branches has O(n) worst-case time complexity (when the matching condition is at the bottom or none match) and O(1) best-case complexity (when the first condition matches).

Applied


19. How are conditionals used in binary search?

At each step of binary search, a three-way conditional compares the target against the middle element (arr[mid]):
• if arr[mid] == target: return mid
• elif arr[mid] < target: discard the left half (low = mid + 1)
• else: discard the right half (high = mid - 1)

20. How are conditionals related to decision trees?

A decision tree in machine learning is essentially a learned hierarchy of nested if-elif-else rules where each internal node splits data using a feature threshold condition (e.g., if petal_length <= 2.45:) and each leaf node outputs a final prediction.


26. Learning resources
Resource	Purpose
Python Control Flow Tutorial	Official conditional statement tutorial
Python Compound Statements	Formal syntax and execution semantics
Python Conditional Expressions	Ternary expressions
PEP 8	Indentation and coding conventions
Python Tutor	Execution tracing
HackerRank Python If-Else	Independent practice

  Competency completion tracker
Lesson 2.2 — Mastery tracker
0/14

[ ] Understand simple if statements
[ ] Understand if-else statements
[ ] Understand if-elif-else ladders
[ ] Understand nested conditions
[ ] Differentiate independent if and elif
[ ] Understand indentation
[ ] Understand conditional expressions
[ ] Understand chained comparisons
[ ] Handle boundary conditions
[ ] Understand guard clauses
[ ] Analyze conditional complexity
[ ] Solve representative coding exercises independently
[ ] Pass the output-based competency test
[ ] Explain practical and interview applications
  ========================================================================================================================
Lesson 2.3 — Structural Pattern Matching (match-case)
ADHI | Topic 02 — Conditionals and Loops


  case {"marks": marks}:


can capture a string as well as an integer.

Additional validation may be necessary.
14. Nested patterns
Patterns can be nested to inspect complex data structures.
student = {    "name": "Adhi",    "scores": {        "python": 90,        "dsa": 85    }}match student:    case {        "name": name,        "scores": {            "python": python_marks,            "dsa": dsa_marks        }    }:        print(name)        print(python_marks)        print(dsa_marks)    case _:        print("Invalid structure")


Output:
Adhi
90
85


Structural diagram
student
|
+-- "name"
|   |
|   +-- "Adhi" ---------> name
|
+-- "scores"
    |
    +-- "python"
    |   |
    |   +-- 90 ---------> python_marks
    |
    +-- "dsa"
        |
        +-- 85 ---------> dsa_marks


This technique is useful when dealing with nested JSON responses and structured application events.
15. AS patterns
AS patterns allow you to match an object against a pattern while also capturing the complete matched object.
Syntax
case pattern as variable:


Example
coordinates = (10, 20)match coordinates:    case (x, y) as point:        print(x)        print(y)        print(point)


Output:
10
20
(10, 20)


Internal working
Subject: (10, 20)
           |   |
           |   |
           v   v
           x   y

Complete subject
       |
       v
     point


This allows you to access both the individual elements and the original object.
OR pattern with AS
status_code = 404match status_code:    case (400 | 401 | 403 | 404) as code:        print("Client error:", code)    case _:        print("Other response")


Output:
Client error: 404


16. Value patterns
Value patterns compare against named values accessed through qualified names.

Recall that bare names are capture patterns.

For named constants, we can use qualified names such as members of an enumeration.
from enum import Enumclass Status(Enum):    SUCCESS = 200    NOT_FOUND = 404    SERVER_ERROR = 500response = Status.NOT_FOUNDmatch response:    case Status.SUCCESS:        print("Successful")    case Status.NOT_FOUND:        print("Resource not found")    case Status.SERVER_ERROR:        print("Server error")


Output:
Resource not found


Capture vs value pattern
case value:
    |
    +-- Capture pattern
    +-- Binds the name to the subject


case Status.SUCCESS:
    |
    +-- Value pattern
    +-- Looks up and compares the named value


Enums and class-based constants will be covered in greater depth during OOP.
17. Class patterns — Introduction
Priority: DO LATER — Object-oriented programming.

Class patterns allow matching objects based on their classes and selected attributes.
value = 100match value:    case bool():        print("Boolean")    case int():        print("Integer")    case float():        print("Floating-point number")    case str():        print("String")    case _:        print("Other type")


Output:
Integer


Class-pattern matching generally uses instance checks, so subclasses may also match.

The Boolean case appears before the integer case because bool is a subclass of int.

Later, during OOP, we will study patterns such as:
case Point(x=0, y=y):    print(y)


and concepts such as __match_args__.

There is no need to study those internals before learning classes and objects.
18. match-case vs if-elif-else
Feature	if-elif-else	match-case
Boolean expressions	Excellent	Through guards
Numerical ranges	Preferred	Possible with guards
Literal value matching	Supported	Supported
Sequence destructuring	Requires additional operations	Directly supported
Dictionary structure matching	Requires additional checks	Directly supported
Extracting matched elements	Manual assignment	Capture patterns
Class-based matching	Manual checks	Class patterns
Default branch	else	case _
Python compatibility	All modern versions	Python 3.10+
Typical DSA problems	Preferred	Occasionally useful
Decision guide
Need to make a decision?
         |
         v
Is the decision mainly based
on Boolean or numerical conditions?
         |
    +----+----+
    |         |
   Yes        No
    |         |
    v         v
Use if     Does the task involve
elif else  structured data or
           multiple patterns?
                  |
             +----+----+
             |         |
            Yes        No
             |         |
             v         v
          Consider    Choose the
          match-case  clearest approach


Do not replace every conditional statement with pattern matching merely because it is a newer feature.

Readability and correctness matter more.
19. Internal working
At a conceptual level, Python processes pattern matching as follows:
Python Source Code
        |
        v
Parse match statement
        |
        v
Evaluate subject once
        |
        v
Consider next pattern
        |
        v
Check required structure
        |
        v
Check specified values
        |
        v
Perform capture bindings
        |
        v
Evaluate guard if present
        |
   +----+----+
   |         |
Success    Failure
   |         |
   v         v
Execute    Continue with
case body  remaining cases
   |
   v
Exit match statement


The exact internal instructions depend on the Python implementation and version.
Variable scope after matching
A successful capture can remain available after the match statement.
data = [10, 20]match data:    case [x, y]:        print("Matched")print(x)print(y)


Output:
Matched
10
20


Pattern matching does not create a separate case-level variable scope.

However, do not assume a variable has been captured if no corresponding pattern succeeded. The handling of partial bindings during failed matches is intentionally not fully specified.
20. Time and space complexity
Pattern matching does not automatically provide constant-time execution.

Its complexity depends on the number of patterns, object structures, guards and operations performed.
Operation	Typical complexity
Fixed-size literal comparison	O(1)
Checking k constant-time cases	O(k) worst case
Matching k fixed-size sequence elements	O(k), assuming constant-time access and comparison
Capturing remaining n sequence elements	O(n) time and space
Checking k dictionary keys	Typically O(k) average
Evaluating a guard	Depends on the expression
Nested structural matching	Depends on the inspected structure
For example:
match numbers:    case [first, *remaining]:        print(first)


Even though the case body only prints the first element, capturing remaining can allocate a list containing the remaining elements.

Therefore, unnecessary starred captures can introduce additional memory usage.

Important: Do not assume Python converts all match-case statements into constant-time jump tables.
21. DSA applications
A. Classifying input structures
data = [10, 20]match data:    case []:        print("Empty input")    case [x]:        print("Single element")    case [x, y]:        print("Two elements")    case _:        print("More than two elements")


This is useful for recognizing special input cases before executing an algorithm.
B. Processing graph edge records
edge = (1, 2, 5)match edge:    case (source, destination, weight):        print("Source:", source)        print("Destination:", destination)        print("Weight:", weight)


Output:
Source: 1
Destination: 2
Weight: 5


Graph representation
Vertex 1 --------5--------> Vertex 2

Edge record:
(1, 2, 5)
 |  |  |
 |  |  +-- Weight
 |  +----- Destination
 +-------- Source


We will study graph representation in detail during DSA.
22. Software engineering applications
A. Command routing
command = ["add", "Python"]match command:    case ["add", task]:        print("Adding task:", task)    case ["remove", task]:        print("Removing task:", task)    case ["list"]:        print("Displaying tasks")    case ["exit"]:        print("Exiting application")    case _:        print("Invalid command")


Output:
Adding task: Python


Application architecture
User Command
      |
      v
Parse command
      |
      v
Pattern Matching
      |
      +-- ["add", task]
      |       |
      |       +-- Add task
      |
      +-- ["remove", task]
      |       |
      |       +-- Remove task
      |
      +-- ["list"]
      |       |
      |       +-- Display tasks
      |
      +-- ["exit"]
      |       |
      |       +-- Exit
      |
      +-- Default
              |
              +-- Invalid command


B. API response processing
response = {    "status": "error",    "code": 404,    "message": "User not found"}match response:    case {"status": "success", "data": data}:        print("Received data:", data)    case {"status": "error", "code": 404, "message": message}:        print("Not found:", message)    case {"status": "error", "message": message}:        print("General error:", message)    case _:        print("Unexpected response")


Output:
Not found: User not found


This is a simplified example of structured response handling. Real applications also require schema validation, exception handling and security checks.
23. AI/ML applications
A. Processing model configurations
config = {    "model": "linear_regression",    "learning_rate": 0.01}match config:    case {"model": "linear_regression", "learning_rate": rate}:        print("Linear regression")        print("Learning rate:", rate)    case {"model": "decision_tree", "max_depth": depth}:        print("Decision tree")        print("Maximum depth:", depth)    case _:        print("Unsupported configuration")


Output:
Linear regression
Learning rate: 0.01


This example assumes a linear regression implementation trained using a learning-rate-based optimization method.
B. Processing structured AI outputs
result = {    "type": "classification",    "label": "positive",    "confidence": 0.92}match result:    case {        "type": "classification",        "label": label,        "confidence": confidence    } if confidence >= 0.8:        print("High-confidence prediction:", label)    case {"type": "classification"}:        print("Prediction requires further review")    case _:        print("Unsupported output")


Output:
High-confidence prediction: positive


Architecture
Input Data
    |
    v
AI/ML Model
    |
    v
Structured Output
    |
    +-- type
    +-- label
    +-- confidence
    |
    v
Pattern Matching
    |
    +-- Expected structure and threshold met
    |       |
    |       +-- Process prediction
    |
    +-- Expected structure but threshold not met
    |       |
    |       +-- Further review
    |
    +-- Unexpected structure
            |
            +-- Handle unsupported output


In production systems, confidence thresholds should be chosen using appropriate evaluation and calibration rather than arbitrary values.
24. Common mistakes and debugging
Mistake	Correct understanding
Using case 1 or 2	Use case 1 \| 2
Placing an unconditional wildcard first	Put it after specific cases
Treating a bare variable as a constant comparison	Bare names capture
Forgetting a colon	Causes SyntaxError
Incorrect indentation	Causes syntax or indentation errors
Assuming strings match sequence patterns	Strings are excluded
Assuming dictionary patterns require exact keys	Additional keys are permitted
Assuming multiple cases execute	Only the first successful case executes
Adding unnecessary break	Pattern matching has no automatic fall-through
Ignoring guard conditions	A matching pattern may still fail its guard
Assuming captured variables always exist	Check that their bindings were established
Assuming matching is always O(1)	Complexity depends on patterns and subjects
Mistake — OR patterns binding different names
Incorrect:
match data:    case [x] | [y, z]:        print("Matched")


Python raises a SyntaxError because the alternatives bind different sets of names.

Valid example:
match data:    case [x, 0] | [0, x]:        print(x)


Both alternatives bind the same name, x.
25. GitHub-ready revision notes
Suggested filename: 04_structural_pattern_matching.md
STRUCTURAL PATTERN MATCHING
===========================

Introduced: Python 3.10

1. BASIC SYNTAX

   match subject:
       case pattern:
           statements
       case _:
           default_statements


2. EXECUTION RULES

   - Subject is evaluated once.
   - Patterns are considered in order.
   - Only the first successful case executes.
   - No automatic fall-through.
   - Default case is optional.


3. LITERAL PATTERN

   case 10:
       statements


4. WILDCARD PATTERN

   case _:
       statements

   Matches anything without binding a name.


5. OR PATTERN

   case 1 | 2 | 3:
       statements

   Matches alternative patterns.


6. CAPTURE PATTERN

   case value:
       statements

   Binds the matched subject to value.


7. GUARD CONDITION

   case x if x > 0:
       statements

   Evaluates an additional condition
   after pattern matching.


8. SEQUENCE PATTERN

   case [x, y]:
       statements

   Matches and extracts sequence elements.


9. STARRED PATTERN

   case [first, *remaining]:
       statements

   Captures remaining elements in a list.


10. MAPPING PATTERN

    case {"name": name}:
        statements

    Matches and extracts dictionary fields.
    Additional keys are permitted.


11. NESTED PATTERN

    case {"point": [x, y]}:
        statements

    Matches nested data structures.


12. AS PATTERN

    case [x, y] as point:
        statements

    Captures both the parts and the
    complete matched object.


13. VALUE PATTERN

    case Status.SUCCESS:
        statements

    Looks up and matches a qualified value.


14. CLASS PATTERN

    case int():
        statements

    Matches instances of a class.


BEST PRACTICES
-----------------------------

- Use if-elif-else for simple conditions.
- Use match-case for structured matching.
- Place specific patterns before general ones.
- Use guards for additional conditions.
- Never confuse capture with comparison.
- Validate unexpected input structures.
- Do not assume constant-time matching.
- Avoid unnecessary starred captures.

  
Part 1: Structural Pattern Matching Exercises (match-case, Python 3.10+)


Beginner


1. Convert numbers 1–7 into weekday names

python
day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid day")
Use code with caution.

2. Classify a month into its quarter using OR patterns

python
month = 8

match month:
    case 1 | 2 | 3:
        print("Q1")
    case 4 | 5 | 6:
        print("Q2")
    case 7 | 8 | 9:
        print("Q3")
    case 10 | 11 | 12:
        print("Q4")
    case _:
        print("Invalid month")
Use code with caution.

3. Build a simple arithmetic calculator using match-case

python
a, b, op = 12, 4, "*"

match op:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "/" if b != 0:
        print(a / b)
    case "/":
        print("Error: Division by zero")
    case _:
        print("Unsupported operator")
Use code with caution.

4. Handle application commands: start, stop, restart, and exit

python
command = "restart"

match command.lower():
    case "start":
        print("Starting service...")
    case "stop":
        print("Stopping service...")
    case "restart":
        print("Restarting service...")
    case "exit":
        print("Exiting application.")
    case _:
        print("Unknown command")
Use code with caution.

5. Classify numbers as positive, negative, or zero using guards

python
num = -7

match num:
    case n if n > 0:
        print("Positive")
    case n if n < 0:
        print("Negative")
    case 0:
        print("Zero")
Use code with caution.

Intermediate


6. Classify coordinates as origin, X-axis, Y-axis, or general point

python
point = (0, 4)

match point:
    case (0, 0):
        print("Origin")
    case (x, 0):
        print(f"On X-axis at x={x}")
    case (0, y):
        print(f"On Y-axis at y={y}")
    case (x, y):
        print(f"General point ({x}, {y})")
Use code with caution.

7. Match empty, single-element, and multiple-element lists

python
items = [10, 20, 30]

match items:
    case []:
        print("Empty list")
    case [single]:
        print(f"Single element: {single}")
    case [first, *rest]:
        print(f"Multiple elements: first={first}, rest={rest}")
Use code with caution.

8. Extract first, middle, and last elements using sequence patterns

python
seq = [1, 2, 3, 4, 5]

match seq:
    case [first, *middle, last]:
        print(f"First: {first}, Middle: {middle}, Last: {last}")
    case _:
        print("Sequence needs at least 2 elements")
Use code with caution.

9. Process a dictionary containing student details

python
student = {"name": "Riya", "marks": 88, "branch": "CSE"}

match student:
    case {"name": name, "marks": marks} if marks >= 40:
        print(f"{name} passed with {marks} marks.")
    case {"name": name, "marks": marks}:
        print(f"{name} failed with {marks} marks.")
    case _:
        print("Incomplete student record")
Use code with caution.

10. Extract values from a nested dictionary

python
user_profile = {
    "id": 101,
    "account": {"username": "arjun_dev", "role": "admin"}
}

match user_profile:
    case {"id": uid, "account": {"username": uname, "role": role}}:
        print(f"User #{uid}: {uname} ({role})")
    case _:
        print("Invalid profile structure")
Use code with caution.

Applied & Advanced


11. Build a command-based task manager

python
tasks = ["Buy milk", "Study Python"]
action = ["add", "Build project"]

match action:
    case ["add", task]:
        tasks.append(task)
        print("Added:", task)
    case ["remove", task] if task in tasks:
        tasks.remove(task)
        print("Removed:", task)
    case ["list"]:
        print("Tasks:", tasks)
    case _:
        print("Invalid task command")
Use code with caution.

12. Handle structured API success and error responses

python
response = {"status": 200, "data": {"items": [1, 2, 3]}}

match response:
    case {"status": 200, "data": payload}:
        print("Success:", payload)
    case {"status": 404}:
        print("Error: Resource not found")
    case {"status": code, "error": msg} if code >= 500:
        print(f"Server Error ({code}): {msg}")
    case _:
        print("Unhandled API response")
Use code with caution.

13. Process different ML model configurations

python
config = {"model": "random_forest", "n_estimators": 200}

match config:
    case {"model": "linear_regression"}:
        print("Training Linear Regression")
    case {"model": "random_forest", "n_estimators": trees} if trees > 0:
        print(f"Training Random Forest with {trees} trees")
    case {"model": "neural_net", "layers": layers, "lr": lr}:
        print(f"Training Neural Net ({len(layers)} layers, lr={lr})")
    case _:
        print("Invalid ML configuration")
Use code with caution.

14. Build a structured event-processing program

python
event = {"type": "click", "target": "submit_btn", "coords": (120, 340)}

match event:
    case {"type": "keypress", "key": "Escape"}:
        print("Closing modal")
    case {"type": "click", "target": btn, "coords": (x, y)}:
        print(f"Clicked '{btn}' at ({x}, {y})")
    case {"type": "scroll", "delta": d} if d != 0:
        print("Scrolled by:", d)
    case _:
        print("Ignored event")
Use code with caution.

15. Implement an application state handler using patterns and guards

python
state = {"status": "authenticated", "role": "editor", "mfa_verified": True}

match state:
    case {"status": "guest"}:
        print("Redirecting to login page")
    case {"status": "authenticated", "mfa_verified": False}:
        print("Prompting for MFA verification")
    case {"status": "authenticated", "role": "admin" | "editor", "mfa_verified": True}:
        print("Granting write access to dashboard")
    case {"status": "authenticated", "mfa_verified": True}:
        print("Granting read-only access")
    case _:
        print("Session corrupted: logging out")
Use code with caution.

Part 2: Pattern Matching Competency Test (Questions 1–10)


Question 1
x = 2

match x:
    case 1:
        print('A')
    case 2:
        print('B')
    case _:
        print('C')
• Output: B
• Why: x (2) matches the literal pattern case 2:.

Question 2
x = 5

match x:
    case 1 | 3 | 5:
        print('Odd')
    case _:
        print('Other')
• Output: Odd
• Why: x (5) matches the OR pattern 1 | 3 | 5.

Question 3
x = -10

match x:
    case n if n > 0:
        print('Positive')
    case n if n < 0:
        print('Negative')
• Output: Negative
• Why: n binds to -10; the first guard n > 0 fails, and the second guard n < 0 succeeds.

Question 4
data = [10, 20, 30]

match data:
    case [first, *rest]:
        print(first, rest)
• Output: 10 [20, 30]
• Why: Sequence unpacking binds first to 10 and *rest to the remaining elements [20, 30].

Question 5
data = {'name': 'Python', 'version': 3}

match data:
    case {'name': name}:
        print(name)
• Output: Python
• Why: Dictionary patterns match partially by default—extra keys like 'version' are ignored as long as 'name' exists.

Question 6
x = 10

match 20:
    case x:
        print(x)
• Output: 20
• Capture Behavior: A bare identifier like case x: is a capture pattern, not a value comparison against the existing variable x = 10. It unconditionally matches 20 and rebinds x to 20.

Question 7
data = 'AB'

match data:
    case [a, b]:
        print('Matched')
    case _:
        print('Not matched')
• Output: Not matched
• Why: Python sequence patterns ([a, b]) intentionally exclude str, bytes, and bytearray so strings are treated as atomic scalars rather than character lists.

Question 8
data = (0, 5)

match data:
    case (0, 0):
        print('Origin')
    case (0, y):
        print('Y-axis', y)
    case (x, y):
        print('Point')
• Output: Y-axis 5
• Why: (0, 5) fails (0, 0) and matches (0, y), binding y = 5 before reaching the catch-all (x, y).

Question 9
value = True

match value:
    case 1:
        print('One')
    case True:
        print('True')
• Output: One
• Why: In Python, bool subclasses int (True == 1), and match-case checks equality (==) for numeric/boolean literals in order. Since case 1: appears first and True == 1 is True, case 1: wins.

Question 10
data = [1, 2]

match data:
    case [a, b] as pair:
        print(a, b, pair)
• Output: 1 2 [1, 2]
• Why: The as pattern unpacks [1, 2] into a = 1 and b = 2 while simultaneously binding the whole matched list to pair.
  
1. What is structural pattern matching?

Structural pattern matching is a control-flow feature that inspects both the shape (structure) and values of an object—such as sequences, dictionaries, literals, or class instances—and simultaneously unpacks its components into variables.

2. In which Python version was it introduced?

It was introduced in Python 3.10 via PEPs 634, 635, and 636.

3. Explain the syntax of match-case.

The match keyword takes a subject expression followed by a colon (:), and an indented series of case blocks tested sequentially from top to bottom:
python
match subject:
    case pattern1:
        action1()
    case pattern2 if guard:
        action2()
    case _:
        default_action()
Use code with caution.

4. What is a wildcard pattern?

The underscore (_) in case _: is the wildcard pattern. It matches any value without binding it to a variable and is typically used as the final catch-all branch.

5. Does pattern matching require break?

No. Unlike switch statements in C or Java, Python match-case blocks do not fall through—once a case matches and executes, execution automatically exits the entire match block.

6. What is an OR pattern?

An OR pattern uses the pipe operator (|) to combine multiple alternative patterns in a single case (e.g., case 400 | 401 | 403: or case "quit" | "exit":).

Essential


7. What is a capture pattern?

A capture pattern is a bare variable name (like case x: or case [first, second]:) that matches any value at that position and binds it to that local variable name.

8. Differentiate capture and value patterns.

• Capture pattern (case x:): Uses a bare identifier, matches anything, and overwrites/binds the variable x with the matched value.
• Value pattern (case Color.RED: or case config.MAX:): Uses a dotted name (attribute lookup) to compare the subject against an existing constant's value by equality without creating or rebinding a variable.

9. What is a guard condition?

A guard condition is an inline if expression attached to a case (e.g., case (x, y) if x == y:). Even if the structural pattern matches, the case only executes if the guard evaluates to True.

17. What happens when no case matches?

If no case pattern succeeds and there is no wildcard (case _:) branch, Python simply does nothing (a no-op) and continues execution after the match block without raising an error.

18. Differentiate match-case and if-elif-else.

• match-case: Built for destructured shape matching—cleanly checking nested lists, dicts, tuples, and class attributes while unpacking variables in one step.
• if-elif-else: Built for arbitrary Boolean expressions—better suited for complex range checks, compound logical expressions (and/or), and unrelated conditions.

Intermediate


10. What is a sequence pattern?

A sequence pattern (written with [...] or (...)) matches fixed- or variable-length sequences (such as list, tuple, range, or collections.abc.Sequence) and unpacks their elements positionally.

11. Can a string match a sequence pattern?

No. Although strings (str), bytes, and bytearray are sequences in Python, structural pattern matching explicitly excludes them from sequence patterns so "AB" is treated as a single atomic value rather than ['A', 'B'].

12. What does a starred pattern capture?

A starred pattern (*rest or *_) inside a sequence pattern captures zero or more remaining elements into a list (or ignores them if *_ is used). At most one starred target is allowed per sequence pattern.

13. What is a mapping pattern?

A mapping pattern (written with {key: pattern}) matches dictionary-like objects (collections.abc.Mapping), verifying that specified keys exist and matching/capturing their corresponding values.

14. Can a dictionary contain additional keys and still match?

Yes. Mapping patterns perform partial matching by default—extra keys in the subject dictionary are ignored unless you explicitly capture them using **rest (or forbid extra keys with **_ disallowed, though **rest lets you inspect len(rest) == 0).

15. What is an AS pattern?

An AS pattern (pattern as name) matches an inner subpattern while simultaneously binding the entire matched object to name (e.g., case [x, y] as point: or case ("http" | "https") as protocol:).

16. What is a nested pattern?

A nested pattern embeds patterns inside other patterns—such as a tuple inside a dictionary inside a list (case [{"user": (name, age)}]:)—allowing deep structural validation and extraction in a single case.

19. Is pattern matching always \(O(1)\)?

No. match-case evaluates case clauses sequentially from top to bottom, making worst-case dispatch \(O(n)\) in the number of cases (plus the cost of inspecting sequence lengths, dictionary keys, and running guards), not a constant-time jump table.

Applied


20. How can pattern matching be used in API development?

In API development, match-case cleanly routes JSON payloads, HTTP status responses, and webhook events based on their schema—for example, separating {"status": 200, "data": payload} from {"status": 422, "errors": details} or dispatching incoming action payloads ({"event": "payment.succeeded", "amount": amt}) without repetitive .get() and isinstance() boilerplate.

  Lesson 2.3 — Mastery tracker
0/11
[ ] Understand match-case syntax and execution
[ ] Understand literal and wildcard patterns
[ ] Understand OR and capture patterns
[ ] Understand guard conditions
[ ] Understand sequence and starred patterns
[ ] Understand mapping and nested patterns
[ ] Understand AS and value patterns
[ ] Differentiate match-case and if-elif-else
[ ] Understand common mistakes and complexity
[ ] Complete essential independent coding exercises
[ ] Pass the competency assessment

=========================================================================================================================================

Lesson 2.4 — While Loop in Python
ADHI | Topic 02 — Conditionals and Loops

The while loop is one of the most important control structures for programming and DSA. It allows you to repeat operations as long as a particular condition remains truthy.

Understanding while loops properly will help you learn binary search, two pointers, linked lists, numerical algorithms and iterative machine learning algorithms.

1. Career relevance
Domain

Applications

DSA

Binary search, two pointers, linked list traversal

Software engineering

Menu-driven applications and retry mechanisms

AI/ML

Iterative optimization and convergence

Backend development

Processing jobs and requests

Automation

Repeating tasks until completion

Mathematics

Numerical computations and iterative methods

Interviews

Logical thinking, loop termination and complexity analysis

2. Prerequisites
You should understand variables, assignment, arithmetic operators, comparison operators, Boolean expressions, conditional statements and indentation.

3. Complete learning scope
Subtopic

Priority

Introduction to iteration

DO NOW

While loop syntax

DO NOW

Internal execution

DO NOW

Initialization, condition and update

DO NOW

Incrementing and decrementing

DO NOW

Counter-controlled loops

DO NOW

Condition-controlled loops

DO NOW

Sentinel-controlled loops

DO NOW

Infinite loops

DO NOW

Simulating do-while loops

DO NOW

Input validation

DO NOW

Loop invariants

DO NOW

Loop termination

DO NOW

Dry-run tables

DO NOW

Off-by-one errors

DO NOW

Time and space complexity

DO NOW

Numerical programming

DO NOW

While-else

DO LATER — Loop control lesson

Nested while loops

DO LATER — Nested loops lesson

Bytecode implementation

OPTIONAL

4. What is a while loop?
A while loop is a control structure that repeatedly executes a block of code while its condition evaluates as truthy.

It is also called an entry-controlled loop or pre-test loop because the condition is evaluated before executing the loop body.

Real-life intuition
While the water bottle is not full:
    Continue filling the bottle.

Once the bottle becomes full:
    Stop filling.
Programming follows the same principle.

WHILE LOOP
==========

Initialization
      |
      v
Check condition <--------------+
      |                        |
  +---+---+                    |
  |       |                    |
 True    False                 |
  |       |                    |
  v       v                    |
Execute  Exit                  |
body     loop                  |
  |                            |
  v                            |
Update state ------------------+
The loop continues until its condition becomes falsy or another control-flow mechanism terminates it.

5. Syntax of a while loop
while condition:
    statement_1
    statement_2

Syntax breakdown
while condition:
  |       |    |
  |       |    +-- Colon
  |       |
  |       +------- Condition to evaluate
  |
  +--------------- Python keyword

    statements
    |
    +------------- Indented loop body
Basic example
i = 1

while i <= 5:
    print(i)
    i += 1

Output:

1
2
3
4
5
6. Three fundamental components
A typical counter-controlled while loop consists of three important components.

i = 1                # Initialization

while i <= 5:        # Condition
    print(i)         # Loop body
    i += 1           # Update

WHILE LOOP COMPONENTS
=====================

1. Initialization
   i = 1
      |
      v
2. Condition
   i <= 5
      |
      v
3. Loop body
   print(i)
      |
      v
4. State update
   i += 1
      |
      +-------> Return to condition
Component

Purpose

Initialization

Establishes the starting state

Condition

Determines whether execution continues

Loop body

Performs the required operation

Update

Changes the program state

These components are common in counter-controlled loops, but not every while loop requires an explicit counter or increment operation.

7. Internal working and dry run
Consider:

i = 1

while i <= 5:
    print(i)
    i += 1

print("Loop completed")

Dry-run table
Iteration

i before condition

Condition

Output

i after update

1

1

True

1

2

2

2

True

2

3

3

3

True

3

4

4

4

True

4

5

5

5

True

5

6

Exit

6

False

—

6

Output:

1
2
3
4
5
Loop completed
Execution diagram
i = 1
  |
  v
1 <= 5 --> True --> Print 1 --> i = 2
                                   |
                                   v
2 <= 5 --> True --> Print 2 --> i = 3
                                   |
                                   v
3 <= 5 --> True --> Print 3 --> i = 4
                                   |
                                   v
4 <= 5 --> True --> Print 4 --> i = 5
                                   |
                                   v
5 <= 5 --> True --> Print 5 --> i = 6
                                   |
                                   v
6 <= 5 --> False --> Exit loop
Interactive dry run
While loop execution simulator
Loop limit

7

i = 1

while i <= 7:
    print(i)
    i += 1

Current i
1
Condition
True
Output generated so far
No output yet

Next iteration will print 1 and increment i.

Important: In a normal terminating while loop with five successful iterations, the condition is evaluated six times.

8. Entry-controlled loop
A while loop checks its condition before the first iteration.

Therefore, it may execute zero times.

i = 10

while i <= 5:
    print(i)

print("Completed")

Output:

Completed
Execution flow
i = 10
   |
   v
10 <= 5?
   |
 False
   |
   v
Skip entire loop body
   |
   v
Continue program
This behaviour is particularly useful when processing potentially empty datasets or collections.

9. Incrementing and decrementing
Incrementing loop
i = 1

while i <= 5:
    print(i)
    i += 1

1 -> 2 -> 3 -> 4 -> 5 -> Exit
Decrementing loop
i = 5

while i >= 1:
    print(i)
    i -= 1

Output:

5
4
3
2
1
5 -> 4 -> 3 -> 2 -> 1 -> Exit
Incrementing by two
i = 2

while i <= 10:
    print(i)
    i += 2

Output:

2
4
6
8
10
Multiplicative updates
i = 1

while i <= 32:
    print(i)
    i *= 2

Output:

1
2
4
8
16
32
1 -> 2 -> 4 -> 8 -> 16 -> 32 -> 64
                                  |
                                  v
                                 Exit
Multiplicative updates are especially important when studying logarithmic time complexity.

10. Classification of while loops
TYPES OF WHILE LOOPS
====================

While Loops
|
+-- Counter-controlled
|   |
|   +-- Based on a numerical counter
|
+-- Condition-controlled
|   |
|   +-- Based on changing program state
|
+-- Sentinel-controlled
|   |
|   +-- Terminates when a special value occurs
|
+-- Infinite loop
|   |
|   +-- Condition remains truthy indefinitely
|
+-- Simulated do-while
    |
    +-- Executes body before termination check
These classifications can overlap. For example, a counter-controlled loop is also controlled by a condition.

A. Counter-controlled loop
A counter-controlled loop uses a variable to track the number of iterations.

count = 1

while count <= 5:
    print("Learning Python")
    count += 1

The counter determines how many times the loop executes.

B. Condition-controlled loop
A condition-controlled loop continues based on changing program state.

battery = 100

while battery > 0:
    print("Battery:", battery)
    battery -= 20

Output:

Battery: 100
Battery: 80
Battery: 60
Battery: 40
Battery: 20
C. Sentinel-controlled loop
A sentinel is a special value used to indicate the end of processing.

number = int(input("Enter a number (-1 to stop): "))

while number != -1:
    print("Received:", number)

    number = int(input("Enter a number (-1 to stop): "))

print("Program terminated")

Example interaction:

Enter a number (-1 to stop): 10
Received: 10

Enter a number (-1 to stop): 25
Received: 25

Enter a number (-1 to stop): -1
Program terminated
Flowchart
        START
          |
          v
     Read input <--------------+
          |                    |
          v                    |
     Input == -1?              |
          |                    |
     +----+----+               |
     |         |               |
    Yes        No              |
     |         |               |
     v         v               |
    END     Process input -----+
The sentinel value must be chosen carefully so it does not conflict with meaningful input.

This example assumes the user enters valid integers. Invalid text would raise ValueError; we will handle that during exception handling.

11. Infinite loops
An infinite loop continues indefinitely because its condition never becomes falsy and execution never otherwise exits the loop.

Example — Missing update
i = 1

while i <= 5:
    print(i)

Output continues:

1
1
1
1
...
Why does this happen?
i = 1
  |
  v
1 <= 5 --> True
  |
  v
Print 1
  |
  v
i remains 1
  |
  +-------> Check condition again
The value of i never changes.

Example — Incorrect update direction
i = 1

while i <= 5:
    print(i)
    i -= 1

The variable moves away from the termination boundary.

1 -> 0 -> -1 -> -2 -> -3 -> ...
Intentional infinite loops
while True:
    command = input("Enter command: ")

    if command == "exit":
        break

    print("Processing:", command)

This is a deliberately indefinite loop with an explicit termination mechanism.

Applications
Intentional indefinite loops are used in interactive applications, command-line interfaces, event processing, server systems and monitoring processes.

Real production applications also need appropriate waiting mechanisms, cancellation and resource management.

Stopping an accidental infinite loop
In a terminal, pressing Ctrl+C will commonly interrupt a running Python program by raising KeyboardInterrupt.

12. Simulating a do-while loop
Some languages provide a do-while loop that executes its body before checking the condition.

Python does not have a dedicated do-while statement.

Difference
WHILE LOOP                  DO-WHILE LOOP
==========                  =============

Check condition             Execute body
      |                           |
      v                           v
Execute if true             Check condition
      |                           |
      v                           v
Repeat                      Repeat if true

Minimum iterations: 0       Minimum iterations: 1
We can simulate do-while behaviour using while True and break.

while True:
    number = int(input("Enter a positive number: "))

    if number > 0:
        break

    print("Invalid input")

print("Accepted:", number)

Flowchart
        START
          |
          v
      Read input <-----------+
          |                  |
          v                  |
      number > 0?            |
          |                  |
     +----+----+             |
     |         |             |
    Yes        No            |
     |         |             |
     v         v             |
    Exit    Show error ------+
     |
     v
 Accepted input
This approach is useful when an operation must execute at least once.

13. Counters and accumulators
These are two fundamental programming patterns that you must master.

Counter
A counter tracks how many times something happens.

i = 1
count = 0

while i <= 5:
    count += 1
    i += 1

print(count)

Output:

5
Accumulator
An accumulator maintains a running result.

i = 1
total = 0

while i <= 5:
    total += i
    i += 1

print(total)

Output:

15
Dry run
Iteration

i

Previous total

Updated total

1

1

0

1

2

2

1

3

3

3

3

6

4

4

6

10

5

5

10

15

Internal representation
total = 0

Iteration 1: total = 0  + 1 = 1
Iteration 2: total = 1  + 2 = 3
Iteration 3: total = 3  + 3 = 6
Iteration 4: total = 6  + 4 = 10
Iteration 5: total = 10 + 5 = 15

Final total = 15
Different accumulator initializations
Operation

Typical initial value

Sum

0

Count

0

Product

1

Factorial

1

String construction

""

List construction

[]

Maximum tracking

First valid element

Minimum tracking

First valid element

Do not automatically initialize a maximum to zero because the input may contain only negative numbers.

14. Numerical programming using while loops
A. Sum of natural numbers
n = 5
i = 1
total = 0

while i <= n:
    total += i
    i += 1

print(total)

Output:

15
Mathematically:

1
+
2
+
3
+
⋯
+
n
=
n
(
n
+
1
)
2
1+2+3+⋯+n= 
2
n(n+1)
​
 
The loop approach requires O(n) iterations. The mathematical formula requires a constant number of arithmetic operations under standard fixed-size arithmetic assumptions.

This demonstrates that choosing a better algorithm can be more valuable than optimizing individual statements.

B. Factorial of a number
The factorial of a non-negative integer is:

n
!
=
1
×
2
×
3
×
⋯
×
n
n!=1×2×3×⋯×n
Also:

0
!
=
1
0!=1
n = 5
i = 1
factorial = 1

while i <= n:
    factorial *= i
    i += 1

print(factorial)

Output:

120
Dry run
Initial factorial = 1

1 * 1  = 1
1 * 2  = 2
2 * 3  = 6
6 * 4  = 24
24 * 5 = 120
The input should be validated because this implementation assumes n is a non-negative integer.

C. Digit extraction
Digit extraction is an important mathematical DSA pattern.

number = 1234

while number > 0:
    digit = number % 10
    print(digit)

    number //= 10

Output:

4
3
2
1
Mathematical working
Original number: 1234

1234 % 10 = 4
1234 // 10 = 123

123 % 10 = 3
123 // 10 = 12

12 % 10 = 2
12 // 10 = 1

1 % 10 = 1
1 // 10 = 0

Condition becomes false.
Key formulas
digit = number % 10
number = number // 10

For positive integers, these operations extract the final decimal digit and remove it from the remaining number.

Applications include reversing numbers, palindromes, digit counting, digit sums and Armstrong numbers.

We will implement these independently during Lesson 2.8.

15. Loop invariants
A loop invariant is a property that remains true at a specified point during every iteration of a loop.

Loop invariants help you reason about algorithm correctness rather than simply trusting that your program works.

Consider:

n = 5
i = 1
total = 0

while i <= n:
    total += i
    i += 1

At the beginning of every iteration:

t
o
t
a
l
=
1
+
2
+
⋯
+
(
i
−
1
)
total=1+2+⋯+(i−1)
Verification
Beginning of iteration

i

total

Invariant

1

1

0

Sum before 1

2

2

1

Sum before 2

3

3

3

Sum before 3

4

4

6

Sum before 4

5

5

10

Sum before 5

Three stages of proving a loop invariant
LOOP INVARIANT
==============

1. Initialization
   |
   +-- Is the property true before
       the first iteration?

2. Maintenance
   |
   +-- If the property is true before
       an iteration, does it remain
       true after that iteration?

3. Termination
   |
   +-- When the loop finishes,
       does the invariant help establish
       the required result?
Loop invariants are particularly important in binary search, sorting algorithms, sliding window, two pointers and interview explanations.

16. Loop termination
A correct terminating loop must make progress toward its exit condition.

i = 1

while i <= 10:
    i += 1

Here, i increases toward the termination boundary.

Termination reasoning
Starting state: i = 1

Termination condition:
    i > 10

Progress:
    i increases by 1 each iteration

Eventually:
    i = 11

Loop terminates.
A useful mathematical technique is to identify a quantity that decreases toward zero.

For the example above:

V
=
11
−
i
V=11−i
During execution, 
V
V decreases by one each iteration until the loop terminates.

This is called a loop variant or ranking function when used formally to establish termination.

Loop invariant

Loop variant

Helps establish correctness

Helps establish termination

A property remains true

A quantity progresses toward a bound

Answers whether the logic is correct

Answers why the loop will stop

17. Off-by-one errors
An off-by-one error occurs when a loop executes one iteration more or less than intended.

Example 1
i = 0

while i < 5:
    print(i)
    i += 1

Output:

0
1
2
3
4
Example 2
i = 0

while i <= 5:
    print(i)
    i += 1

Output:

0
1
2
3
4
5
The difference is one additional iteration.

Boundary comparison
Initialization

Condition

Values

Iterations

i = 0

i < 5

0–4

5

i = 0

i <= 5

0–5

6

i = 1

i < 5

1–4

4

i = 1

i <= 5

1–5

5

Important DSA application
A list of length n has valid non-negative indices from 0 through n - 1.

List:  [10, 20, 30, 40, 50]

Index:   0   1   2   3   4

Length: 5

Valid condition:
    i < len(numbers)

Incorrect condition:
    i <= len(numbers)
The incorrect condition eventually attempts to access index 5, which does not exist.

18. Time and space complexity
While loops can have different complexities depending on their conditions and updates.

A. Constant time — O(1)
i = 1

while i <= 10:
    i += 1

The number of iterations is fixed and independent of input size.

B. Linear time — O(n)
i = 0

while i < n:
    i += 1

The loop executes n times for a non-negative integer n.

C. Linear time with larger steps
i = 0

while i < n:
    i += 2

Approximately:

n
2
2
n
​
 
iterations.

Big-O complexity:

O
(
n
)
O(n)
Constant factors are ignored in asymptotic notation.

D. Logarithmic time — O(log n)
i = 1

while i <= n:
    i *= 2

For example, when n = 16:

Iteration 1: i = 1
Iteration 2: i = 2
Iteration 3: i = 4
Iteration 4: i = 8
Iteration 5: i = 16

Next value: 32
Loop exits.
After 
k
k updates:

i
=
2
k
i=2 
k
 
The loop stops when:

2
k
>
n
2 
k
 >n
Therefore:

k
≈
log
⁡
2
n
k≈log 
2
​
 n
Time complexity:

O
(
log
⁡
n
)
O(logn)
E. Repeated division
while n > 0:
    n //= 2

For a positive integer n, this performs O(log n) iterations.

Complexity comparison
How loop updates affect iteration count
Input size n
64
2644096
Fixed 10 iterations — O(1)

10

i *= 2 — O(log n)

7

i += 2 — O(n)

32

i += 1 — O(n)

64

Doubling the loop variable produces substantially fewer iterations than incrementing it by one as input size increases.
Complexity summary
Update operation

Typical iteration complexity

i += 1

O(n)

i += 2

O(n)

i += 10

O(n)

i -= 1

O(n), starting from n toward zero

i *= 2

O(log n)

i *= 3

O(log n)

i //= 2

O(log n), for positive starting n

i //= 10

O(log n), for positive starting n

These are standard iteration-count complexities assuming appropriate initialization, terminating conditions and constant-time loop bodies. Python's arbitrary-precision integer arithmetic can introduce additional computational costs for very large values.

Space complexity
i = 0
total = 0

while i < n:
    total += i
    i += 1

Auxiliary space is conventionally O(1), assuming fixed-size numeric values.

But:

i = 0
numbers = []

while i < n:
    numbers.append(i)
    i += 1

The constructed list uses O(n) additional space.

A loop does not automatically have O(1) space complexity. It depends on what the program stores.

19. DSA applications
A. Array traversal
numbers = [10, 20, 30, 40]

i = 0

while i < len(numbers):
    print(numbers[i])
    i += 1

Internal representation
Index       0       1       2       3
          +-------+-------+-------+-------+
Array     |  10   |  20   |  30   |  40   |
          +-------+-------+-------+-------+
              ^
              i

Iteration 1: i = 0 -> 10
Iteration 2: i = 1 -> 20
Iteration 3: i = 2 -> 30
Iteration 4: i = 3 -> 40
Exit:        i = 4
Time complexity: O(n).

Auxiliary space: O(1).

B. Linear search
numbers = [10, 20, 30, 40]
target = 30

i = 0
found = False

while i < len(numbers):
    if numbers[i] == target:
        found = True
        break

    i += 1

print(found)

Output:

True
Dry run
Target = 30

[10, 20, 30, 40]
  ^
  |
  i = 0
  10 != 30

[10, 20, 30, 40]
      ^
      |
      i = 1
      20 != 30

[10, 20, 30, 40]
          ^
          |
          i = 2
          30 == 30

Found. Exit loop.
Best-case time: O(1).

Worst-case time: O(n).

Auxiliary space: O(1).

C. Two-pointer technique
numbers = [10, 20, 30, 40, 50]

left = 0
right = len(numbers) - 1

while left < right:
    numbers[left], numbers[right] = (
        numbers[right], numbers[left]
    )

    left += 1
    right -= 1

print(numbers)

Output:

[50, 40, 30, 20, 10]
Pointer movement
Initial:

[10, 20, 30, 40, 50]
  L               R

Swap:

[50, 20, 30, 40, 10]
      L       R

Swap:

[50, 40, 30, 20, 10]
          L
          R

Stop when left >= right.
Time complexity: O(n).

Auxiliary space: O(1).

We will revisit this pattern during DSA.

D. Binary search
Binary search commonly uses a while loop.

while low <= high:
    mid = (low + high) // 2

    # Compare the middle element
    # Update low or highLesson 2.4 — While Loop in Python
ADHI | Topic 02 — Conditionals and Loops

The while loop is one of the most important control structures for programming and DSA. It allows you to repeat operations as long as a particular condition remains truthy.

Understanding while loops properly will help you learn binary search, two pointers, linked lists, numerical algorithms and iterative machine learning algorithms.

1. Career relevance
Domain

Applications

DSA

Binary search, two pointers, linked list traversal

Software engineering

Menu-driven applications and retry mechanisms

AI/ML

Iterative optimization and convergence

Backend development

Processing jobs and requests

Automation

Repeating tasks until completion

Mathematics

Numerical computations and iterative methods

Interviews

Logical thinking, loop termination and complexity analysis

2. Prerequisites
Auxiliary space: O(1).

Sorted search space

[10, 20, 30, 40, 50, 60, 70]
  L           M           R

Compare middle element with target.
              |
              v
Eliminate approximately half
of the remaining search space.
              |
              v
Repeat until found or exhausted.
Time complexity of standard binary search: O(log n).

E. Linked list traversal
current = head

while current is not None:
    print(current.data)
    current = current.next

head
 |
 v
+------+     +------+     +------+
|  10  |---->|  20  |---->|  30  |----> None
+------+     +------+     +------+
   ^
 current

Move current to the next node
during every iteration.
The loop terminates when current becomes None, assuming the linked list does not contain a cycle.

20. Software engineering applications
A. Menu-driven application
choice = ""

while choice != "3":
    print("1. View profile")
    print("2. View settings")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Profile displayed")

    elif choice == "2":
        print("Settings displayed")

    elif choice == "3":
        print("Exiting")

    else:
        print("Invalid choice")

Application architecture
Application Start
       |
       v
Display Menu <---------------+
       |                     |
       v                     |
Read user choice             |
       |                     |
       +-- View profile -----+
       |                     |
       +-- View settings ----+
       |                     |
       +-- Invalid choice ---+
       |
       +-- Exit
            |
            v
           END
B. Limited retry mechanism
MAX_ATTEMPTS = 3
attempts = 0
success = False

while attempts < MAX_ATTEMPTS and not success:
    response = input("Type 'yes' to confirm: ")
    attempts += 1

    if response == "yes":
        success = True

if success:
    print("Confirmed")
else:
    print("Maximum attempts reached")

This demonstrates a loop controlled by multiple conditions.

Retry mechanisms in real software may also require delays, timeouts and appropriate exception handling.

21. AI/ML applications
A. Iterative optimization
Many machine learning algorithms repeatedly update model parameters to reduce an objective function.

Consider the mathematical function:

f
(
x
)
=
(
x
−
3
)
2
f(x)=(x−3) 
2
 
Its minimum occurs at:

x
=
3
x=3
We can use gradient descent to approach this minimum.

The derivative is:

f
′
(
x
)
=
2
(
x
−
3
)
f 
′
 (x)=2(x−3)
Update rule:

x
new
=
x
old
−
α
f
′
(
x
)
x 
new
​
 =x 
old
​
 −αf 
′
 (x)
Where 
α
α represents the learning rate.

x = 10.0
learning_rate = 0.1
tolerance = 0.0001
max_iterations = 1000

iteration = 0

while abs(2 * (x - 3)) > tolerance and iteration < max_iterations:
    gradient = 2 * (x - 3)

    x = x - learning_rate * gradient

    iteration += 1

print("Estimated minimum:", x)
print("Iterations:", iteration)

Conceptual architecture
GRADIENT DESCENT
================

Initialize parameter
        |
        v
Calculate gradient
        |
        v
Convergence reached?
        |
   +----+----+
   |         |
  Yes        No
   |         |
   v         v
 Stop     Update parameter
             |
             v
         Update iteration
             |
             +-------> Repeat
A maximum iteration limit prevents this example from running indefinitely if convergence is not reached.

Interactive gradient descent demonstration
Iterative optimization simulator
Objective function: f(x) = (x − 3)² · Optimal x = 3
Learning rate

0.10

Number of iterations

10


Final parameter
3.751619
Final loss
0.564932
You are not expected to master gradient descent now. The objective is to understand how while loops support iterative mathematical algorithms.

B. Model convergence
Machine Learning Training
|
+-- Initialize model
|
+-- Calculate prediction
|
+-- Calculate loss
|
+-- Update parameters
|
+-- Check stopping conditions
|   |
|   +-- Converged?
|   +-- Maximum iterations reached?
|
+-- Repeat if required
|
+-- Return trained model
In practice, frameworks such as PyTorch and TensorFlow often use for loops for fixed training epochs and other stopping mechanisms for convergence.

22. Internal execution of while loops
At a conceptual level, CPython compiles Python source into bytecode and executes instructions that evaluate conditions and control execution flow.

Python Source Code
        |
        v
Parser
        |
        v
Abstract Syntax Tree
        |
        v
Bytecode Compilation
        |
        v
Evaluate loop condition <-----+
        |                     |
   +----+----+                |
   |         |                |
  True      False             |
   |         |                |
   v         v                |
Execute     Exit              |
loop body   loop              |
   |                          |
   +--------------------------+
Optional experiment
import dis


def countdown(n):
    while n > 0:
        n -= 1


dis.dis(countdown)

This displays CPython bytecode for the function.

OPTIONAL: Understand the execution mechanism, but do not memorize version-specific bytecode instructions.

23. Common mistakes and debugging
Mistake

Consequence

Forgetting initialization

NameError or incorrect state

Forgetting the update

Potential infinite loop

Updating in the wrong direction

Loop may never terminate

Incorrect comparison operator

Off-by-one error

Incorrect indentation

Incorrect execution or syntax error

Updating before processing

Skipping intended values

Updating the wrong variable

Incorrect results or infinite loop

Using zero as the initial product

Product remains zero

Accessing invalid list indices

IndexError

Ignoring empty input

Unexpected results

Using exact floating-point equality for convergence

Loop may not terminate as expected

Assuming every while loop is O(n)

Incorrect complexity analysis

Mistake 1 — Update position
i = 1

while i <= 5:
    i += 1
    print(i)

Output:

2
3
4
5
6
The update occurs before printing.

Mistake 2 — Incorrect indentation
i = 1

while i <= 5:
    print(i)

i += 1

The increment is outside the loop, potentially causing an infinite loop.

Mistake 3 — Incorrect boundary
numbers = [10, 20, 30]

i = 0

while i <= len(numbers):
    print(numbers[i])
    i += 1

The program eventually raises IndexError.

Mistake 4 — Multiplication starting from zero
i = 0

while i < 100:
    i *= 2

Because zero multiplied by two remains zero, the loop never makes progress.

Debugging methodology
WHILE LOOP DEBUGGING
====================

1. Check initialization.
          |
          v
2. Evaluate the condition manually.
          |
          v
3. Trace the loop body.
          |
          v
4. Check the state update.
          |
          v
5. Verify progress toward termination.
          |
          v
6. Check boundary values.
          |
          v
7. Verify expected output.
          |
          v
8. Analyze time and space complexity.
24. GitHub-ready revision notes
Suggested filename: 05_while_loop.md

PYTHON WHILE LOOP
=================

1. DEFINITION

   A while loop repeatedly executes
   a block of code while its condition
   evaluates as truthy.

2. SYNTAX

   initialization

   while condition:
       statements
       update

3. EXECUTION FLOW

   Initialize
       |
       v
   Check condition <-----+
       |                 |
    True / False         |
       |                 |
   Execute or exit       |
       |                 |
   Update state ---------+

4. ENTRY-CONTROLLED LOOP

   The condition is evaluated before
   executing the body.

   Minimum iterations: 0

5. LOOP TYPES

   - Counter-controlled
   - Condition-controlled
   - Sentinel-controlled
   - Intentional infinite loop
   - Simulated do-while

6. COUNTERS AND ACCUMULATORS

   Counter:
       Tracks number of occurrences.

   Accumulator:
       Maintains a running result.

7. LOOP INVARIANT

   A property that remains true at
   a specified point in each iteration.

   Used to establish correctness.

8. LOOP TERMINATION

   Each iteration should make progress
   toward an exit condition when
   termination is required.

9. OFF-BY-ONE ERRORS

   Incorrect boundaries cause one
   extra or missing iteration.

10. COMPLEXITY

    i += 1   -> O(n)
    i += 2   -> O(n)
    i *= 2   -> O(log n)
    i //= 2  -> O(log n)

    Assuming suitable initialization,
    conditions and constant-time bodies.

11. APPLICATIONS

    - Array traversal
    - Linear search
    - Binary search
    - Two pointers
    - Linked list traversal
    - Numerical programming
    - Input validation
    - Iterative optimization

12. BEST PRACTICES

    - Initialize variables correctly.
    - Check termination conditions.
    - Update the correct variables.
    - Dry-run boundary cases.
    - Avoid accidental infinite loops.
    - Analyze complexity.
    - Test empty and invalid inputs.
    - Prefer clear loop conditions.
25. Independent coding exercise bank

Level 1 — Basic while Loops (1–10)


1. Print numbers from 1 to N

python
n = 5
i = 1
while i <= n:
    print(i, end=" ")
    i += 1
Use code with caution.

2. Print numbers from N to 1

python
n = 5
while n >= 1:
    print(n, end=" ")
    n -= 1
Use code with caution.

3. Print all even numbers from 1 to N

python
n = 10
i = 2
while i <= n:
    print(i, end=" ")
    i += 2
Use code with caution.

4. Print all odd numbers from 1 to N

python
n = 10
i = 1
while i <= n:
    print(i, end=" ")
    i += 2
Use code with caution.

5. Calculate the sum of natural numbers (1 to N)

python
n = 10
total, i = 0, 1
while i <= n:
    total += i
    i += 1
print("Sum:", total)
Use code with caution.

6. Calculate the sum of even numbers (1 to N)

python
n = 10
total, i = 0, 2
while i <= n:
    total += i
    i += 2
print("Even Sum:", total)
Use code with caution.

7. Calculate the factorial of a number

python
n = 5
fact, i = 1, 1
while i <= n:
    fact *= i
    i += 1
print("Factorial:", fact)
Use code with caution.

8. Print the multiplication table of a number

python
num = 7
i = 1
while i <= 10:
    print(f"{num} x {i} = {num * i}")
    i += 1
Use code with caution.

9. Print powers of two up to N

python
n = 100
power = 1
while power <= n:
    print(power, end=" ")
    power *= 2
Use code with caution.

10. Count numbers divisible by 3 between 1 and N

python
n = 20
count, i = 0, 1
while i <= n:
    if i % 3 == 0:
        count += 1
    i += 1
print("Count:", count)
Use code with caution.

Level 2 — Numerical Programming (11–20)


11. Count the digits in a non-negative integer, including zero

python
num = 0
if num == 0:
    count = 1
else:
    count = 0
    while num > 0:
        count += 1
        num //= 10
print("Digits:", count)
Use code with caution.

12. Find the sum of digits

python
num = 1234
total = 0
while num > 0:
    total += num % 10
    num //= 10
print("Sum of digits:", total)
Use code with caution.

13. Find the product of digits

python
num = 234
product = 1 if num > 0 else 0
while num > 0:
    product *= num % 10
    num //= 10
print("Product of digits:", product)
Use code with caution.

14. Reverse an integer

python
num = 12345
rev = 0
while num > 0:
    rev = rev * 10 + (num % 10)
    num //= 10
print("Reversed:", rev)
Use code with caution.

15. Check whether a non-negative integer is a palindrome

python
num = 1221
original, rev = num, 0
while num > 0:
    rev = rev * 10 + (num % 10)
    num //= 10
print("Palindrome:", original == rev)
Use code with caution.

16. Find the largest digit in an integer

python
num = 4927
max_digit = 0
while num > 0:
    digit = num % 10
    if digit > max_digit:
        max_digit = digit
    num //= 10
print("Largest digit:", max_digit)
Use code with caution.

17. Count even and odd digits

python
num = 123456
even = odd = 0
if num == 0:
    even = 1
while num > 0:
    if (num % 10) % 2 == 0:
        even += 1
    else:
        odd += 1
    num //= 10
print(f"Even: {even}, Odd: {odd}")
Use code with caution.

18. Generate the first N Fibonacci numbers

python
n = 8
a, b, count = 0, 1, 0
while count < n:
    print(a, end=" ")
    a, b = b, a + b
    count += 1
Use code with caution.

19. Check whether a number is an Armstrong number

python
num = 153
original = num
digits = len(str(num))
total = 0
while num > 0:
    total += (num % 10) ** digits
    num //= 10
print("Armstrong:", total == original)
Use code with caution.

20. Find the GCD of two integers using Euclid's algorithm

python
a, b = 48, 18
while b != 0:
    a, b = b, a % b
print("GCD:", a)
Use code with caution.

Level 3 — Data Structures & Algorithms (21–30)


21. Traverse an array using a while loop

python
arr = [10, 20, 30, 40]
i = 0
while i < len(arr):
    print(arr[i], end=" ")
    i += 1
Use code with caution.

22. Calculate the sum of array elements

python
arr = [10, 20, 30, 40]
total, i = 0, 0
while i < len(arr):
    total += arr[i]
    i += 1
print("Sum:", total)
Use code with caution.

23. Find the largest element without using max()

python
arr = [14, 72, 35, 91, 28]
largest = arr[0]
i = 1
while i < len(arr):
    if arr[i] > largest:
        largest = arr[i]
    i += 1
print("Largest:", largest)
Use code with caution.

24. Find the smallest element without using min()

python
arr = [14, 72, 35, 91, 28]
smallest = arr[0]
i = 1
while i < len(arr):
    if arr[i] < smallest:
        smallest = arr[i]
    i += 1
print("Smallest:", smallest)
Use code with caution.

25. Implement linear search

python
arr = [10, 25, 30, 45, 50]
target = 30
i, found_idx = 0, -1
while i < len(arr):
    if arr[i] == target:
        found_idx = i
        break
    i += 1
print("Index:", found_idx)
Use code with caution.

26. Count occurrences of a target element

python
arr = [2, 5, 2, 8, 2, 9]
target = 2
count = i = 0
while i < len(arr):
    if arr[i] == target:
        count += 1
    i += 1
print("Occurrences:", count)
Use code with caution.

27. Reverse a list in place using two pointers

python
arr = [1, 2, 3, 4, 5]
left, right = 0, len(arr) - 1
while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1
print("Reversed list:", arr)
Use code with caution.

28. Check whether a string is a palindrome using two pointers

python
s = "madam"
left, right = 0, len(s) - 1
is_palindrome = True
while left < right:
    if s[left] != s[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1
print("Palindrome:", is_palindrome)
Use code with caution.

29. Find the second-largest distinct element

python
arr = [10, 20, 4, 45, 99, 99]
first = second = None
i = 0
while i < len(arr):
    val = arr[i]
    if first is None or val > first:
        second = first
        first = val
    elif val != first and (second is None or val > second):
        second = val
    i += 1
print("Second largest:", second)
Use code with caution.

30. Implement binary search on a sorted array

python
arr = [5, 12, 23, 34, 45, 56, 78]
target = 45
low, high, found_idx = 0, len(arr) - 1, -1

while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        found_idx = mid
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

print("Found at index:", found_idx)
Use code with caution.

Level 4 — Practical Applications (31–40)


31. Menu-driven calculator

python
while True:
    choice = input("\n1.Add  2.Sub  3.Mul  4.Div  5.Exit: ")
    if choice == "5":
        break
    a = float(input("First number: "))
    b = float(input("Second number: "))
    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        print("Result:", "Error: div by 0" if b == 0 else a / b)
Use code with caution.

32. Number guessing game with limited attempts

python
secret = 7
attempts = 3
while attempts > 0:
    guess = int(input(f"Guess (attempts left {attempts}): "))
    if guess == secret:
        print("You won!")
        break
    print("Too high!" if guess > secret else "Too low!")
    attempts -= 1
else:
    print("Out of attempts! Secret was:", secret)
Use code with caution.

33. Sentinel-controlled marks collection program

python
total = count = 0
while True:
    mark = float(input("Enter mark (-1 to stop): "))
    if mark == -1:
        break
    total += mark
    count += 1
print("Average:", total / count if count > 0 else 0)
Use code with caution.

34. Positive-number input validator

python
num = -1
while num <= 0:
    num = float(input("Enter a positive number: "))
print("Accepted:", num)
Use code with caution.

35. Simple ATM transaction simulation

python
balance = 5000
while True:
    op = input("\n1.Balance  2.Deposit  3.Withdraw  4.Exit: ")
    if op == "1":
        print("Balance:", balance)
    elif op == "2":
        balance += float(input("Deposit amount: "))
    elif op == "3":
        amt = float(input("Withdraw amount: "))
        if amt <= balance:
            balance -= amt
            print("Withdrawn:", amt)
        else:
            print("Insufficient funds")
    elif op == "4":
        break
Use code with caution.

36. Simulate an inventory system using a menu

python
stock = 50
while True:
    cmd = input("\n1.View  2.Add Stock  3.Sell  4.Exit: ")
    if cmd == "1":
        print("Current stock:", stock)
    elif cmd == "2":
        stock += int(input("Quantity to add: "))
    elif cmd == "3":
        qty = int(input("Quantity to sell: "))
        if qty <= stock:
            stock -= qty
        else:
            print("Not enough stock")
    elif cmd == "4":
        break
Use code with caution.

37. Limited retry mechanism

python
MAX_RETRIES = 3
attempt = 0
connected = False

while attempt < MAX_RETRIES:
    attempt += 1
    print(f"Attempt {attempt}: Connecting...")
    # Simulate failure (set connected = True to test success)
    if connected:
        print("Connected!")
        break
else:
    print("Connection failed after 3 retries.")
Use code with caution.

38. Simulate population growth until a target is reached

python
population = 1000
target = 2000
growth_rate = 0.08
years = 0

while population < target:
    population += population * growth_rate
    years += 1

print(f"Target reached in {years} years (Population: {int(population)})")
Use code with caution.

39. Simple iterative approximation algorithm (Newton's method for \(\sqrt{x}\))

python
x = 25.0
guess = x / 2.0
tolerance = 1e-6

while abs(guess * guess - x) > tolerance:
    guess = 0.5 * (guess + x / guess)

print("Approximated sqrt:", round(guess, 6))
Use code with caution.

40. Simulate gradient descent for a mathematical function (f(x) = (x - 3)²)

python
x = 10.0          # Starting point
lr = 0.1          # Learning rate
tolerance = 1e-6

while True:
    grad = 2 * (x - 3)   # Derivative f'(x) = 2(x - 3)
    step = lr * grad
    x -= step
    if abs(step) < tolerance:
        break

print("Minimum found at x =", round(x, 5))


  INTEERVIEW QUESTIONS:
  
Basic


1. What is a while loop?

A while loop is a control-flow structure that repeatedly executes an indented block of code as long as a given Boolean condition evaluates to truthy.

2. Why is it called an entry-controlled loop?

Because the loop condition is evaluated before entering the loop body on every iteration—meaning control enters the body only if the condition passes first.

3. Can a while loop execute zero times?

Yes. If the loop condition evaluates to False on the very first check before the first iteration, the loop body is skipped completely and executes 0 times.

4. What are the components of a counter-controlled loop?

A counter-controlled loop requires three parts:
1. Initialization: Setting a starting value before the loop (i = 0).
2. Condition: Testing the counter against a boundary (while i < n:).
3. Update: Incrementing or decrementing the counter inside the loop (i += 1).

8. Does Python support a do-while statement?

No. Python does not have a built-in do-while keyword or syntax; all standard Python loops (while and for) are entry-controlled.

Essential


5. What is an infinite loop?

An infinite loop is a loop whose terminating condition never becomes False (and contains no reachable break or return), causing the loop body to execute endlessly until externally interrupted.

6. How can an accidental infinite loop occur?

• Forgetting the update step: Omitting i += 1 inside a while loop.
• Updating in the wrong direction: Using i -= 1 instead of i += 1 when checking while i < 10:.
• Unreachable boundary condition: Checking an exact equality (while x != 10:) when x steps by 2 (x += 2) and skips right past 10.

10. What is an accumulator?

An accumulator is a variable initialized before a loop (e.g., total = 0 or product = 1) that progressively aggregates or combines values across iterations (total += item).

11. Differentiate counters and accumulators.

• Counter: Tracks how many times an event or iteration occurs by stepping by a fixed constant (usually +1 or -1).
• Accumulator: Tracks a running total, product, or collection by combining variable data values on each step (total += mark).

15. What is an off-by-one error?

An off-by-one error occurs when a loop executes one iteration too many or one too few—typically caused by mixing up < vs. <=, > vs. >=, or starting a counter at 1 instead of 0 (or vice versa).

16. Why is doubling a loop variable logarithmic?

When a variable starts at 1 and doubles each step (i *= 2), after \(k\) iterations its value is \(2^{k}\). Reaching \(n\) requires solving \(2^k = n\), which takes \(k = \log_2(n)\) steps—giving \(O(\log n)\) time complexity.

17. Does every while loop have \(O(n)\) complexity?

No. A while loop's time complexity depends on how the loop variable changes and when it terminates:
• \(O(1)\): Bounded by a fixed constant (while i < 5:).
• \(O(\log n)\): Halving or doubling the search space each iteration (binary search, integer digit extraction num //= 10).
• \(O(n)\): Linear stepping (i += 1).
• \(O(n^2)\): Nested loops where an inner loop runs \(n\) times per outer step.

Intermediate


7. What is a sentinel-controlled loop?

A sentinel-controlled loop repeats until it encounters a special pre-agreed input value—called a sentinel (such as -1, 0, or "quit")—that signals the end of data when the total number of inputs is unknown in advance.

9. How can do-while behaviour be simulated?

By using an unconditional while True: loop that executes the body first and places an if not condition: break check at the end of the loop body:
python
while True:
    num = int(input("Enter a positive number: "))
    if num > 0:
        break
Use code with caution.

12. What is a loop invariant?

A loop invariant is a logical property or condition about program variables that holds true before the loop begins, after every single iteration, and upon loop termination—used to prove that an algorithm produces the right result.

13. What is a loop variant?

A loop variant (or termination function) is an integer-valued expression dependent on loop variables that is strictly decreasing on every iteration and bounded below (e.g., high - low in binary search), proving the loop cannot run forever.

14. How do you establish loop termination?

To prove a while loop terminates, identify a loop variant (a non-negative integer metric) and show two things:
1. Every iteration strictly decreases the variant by at least 1.
2. Once the variant drops to 0 (or below its lower bound), the loop condition is guaranteed to become False.

Applied


18. How are while loops used in binary search?

A while low <= high: loop maintains two boundary indices (low and high) on a sorted array. On each iteration, it checks the midpoint mid = (low + high) // 2 and narrows the search window by half (low = mid + 1 or high = mid - 1) until the target is found or low > high.

19. How are while loops used in linked lists?

Because linked lists lack contiguous indexing and a built-in length, traversal uses a pointer loop (curr = head; while curr is not None:) that processes curr.val and advances via curr = curr.next until reaching None (or uses slow/fast pointers like while fast and fast.next: for cycle detection and finding midpoints).

20. How are while loops used in iterative optimization?

Algorithms like gradient descent and Newton's method run inside a while loop that updates parameters (x -= lr * grad) step by step until a convergence criterion is met—such as the step size or gradient magnitude falling below a tiny tolerance (abs(step) < 1e-6) or hitting a maximum iteration cap.

  While loop mastery tracker
0/13

[ ] Explain while loop syntax and execution
[ ] Understand initialization, condition and update
[ ] Perform dry runs independently
[ ] Understand counters and accumulators
[ ] Understand sentinel-controlled loops
[ ] Identify and prevent infinite loops
[ ] Understand simulated do-while loops
[ ] Understand loop invariants and termination
[ ] Identify off-by-one errors
[ ] Analyze linear and logarithmic complexity
[ ] Implement essential numerical programs
[ ] Implement basic DSA applications
[ ] Pass the competency assessment

 = ======================================================================================================================
Lesson 2.5 — For Loop in Python
ADHI | Topic 02 — Conditionals and Loops

The for loop is one of the most frequently used control structures in Python. It is essential for traversing data structures, solving DSA problems, processing datasets, automating tasks and training machine learning models.

Unlike a while loop, Python's for loop primarily works by obtaining successive elements from an iterable.  

  What is a for loop?
A for loop repeatedly executes a block of code by obtaining successive elements from an iterable.

An iterable is an object capable of providing its elements one at a time.
Example
numbers = [10, 20, 30, 40]for number in numbers:    print(number)


Output:
10
20
30
40


Execution diagram
Iterable: [10, 20, 30, 40]

          +----+----+----+----+
          | 10 | 20 | 30 | 40 |
          +----+----+----+----+
             |    |    |    |
             v    v    v    v

Iteration 1: number = 10
Iteration 2: number = 20
Iteration 3: number = 30
Iteration 4: number = 40

No more elements.
Loop terminates.


Unlike a traditional counter-controlled loop, Python automatically obtains the next element.
5. Syntax of a for loop
for variable in iterable:    statements


Syntax breakdown
for number in numbers:
 |     |    |     |   |
 |     |    |     |   +-- Colon
 |     |    |     |
 |     |    |     +------ Iterable
 |     |    |
 |     |    +------------ Keyword
 |     |
 |     +----------------- Loop variable
 |
 +----------------------- for keyword

    print(number)
         |
         +--------------- Loop body


Important properties
- The iterable expression is evaluated once.
- An iterator is obtained from the iterable.
- The loop variable receives successive elements.
- The loop terminates when the iterator is exhausted, unless another control-flow mechanism terminates it earlier.
- The loop may execute zero times if the iterable is empty.
- No manual counter update is required for ordinary element traversal.
6. Iterable vs iterator
Understanding this distinction will help you later when learning generators and memory-efficient data processing.
Iterable
An iterable is an object from which Python can obtain an iterator.

Examples:
Common Python Iterables
|
+-- String
+-- List
+-- Tuple
+-- Dictionary
+-- Set
+-- Range
+-- File object


Iterator
An iterator is an object that provides successive elements and signals when no more elements are available.

Python provides two important functions:
Function	Purpose
iter()	Obtains an iterator from an iterable
next()	Obtains the next element from an iterator
Example
numbers = [10, 20, 30]iterator = iter(numbers)print(next(iterator))print(next(iterator))print(next(iterator))


Output:
10
20
30


Calling next(iterator) again raises StopIteration.
Internal diagram
Iterable
[10, 20, 30]
      |
      | iter()
      v
+-------------------+
| Iterator          |
| Current position  |
+-------------------+
      |
      | next()
      v
     10
      |
      | next()
      v
     20
      |
      | next()
      v
     30
      |
      | next()
      v
 StopIteration


Iterable vs iterator comparison
Iterable	Iterator
Can provide an iterator	Provides successive elements
Supports the iteration protocol	Supports __next__() and __iter__()
Lists can be traversed repeatedly	Usually consumed as iteration progresses
Example: [1, 2, 3]	Example: iter([1, 2, 3])
Every iterator is also iterable, but not every iterable is itself an iterator.

We will study the complete iterator protocol during Topic 08.
7. Internal working of a for loop
Consider:
numbers = [10, 20, 30]for number in numbers:    print(number)


Conceptually, Python performs operations similar to:
iterator = iter(numbers)while True:    try:        number = next(iterator)    except StopIteration:        break    print(number)


This is a conceptual equivalent explaining the iteration mechanism, not a literal translation performed by the interpreter.
Execution flowchart
             START
               |
               v
       Evaluate iterable
               |
               v
       Obtain iterator
               |
               v
       Request next item <---------+
               |                  |
       +-------+-------+          |
       |               |          |
   Item exists    Iterator        |
       |          exhausted       |
       v               |          |
Assign item to         v          |
loop variable         END         |
       |                          |
       v                          |
Execute loop body ----------------+


The for loop automatically handles normal iterator exhaustion. You do not usually need to catch StopIteration yourself.
8. The range() function
range() creates an immutable sequence representing an arithmetic progression of integers.

It is commonly used when an operation must repeat a specific number of times.

Technically, range is a built-in type, and calling range() constructs a range object.
Three syntax forms
range(stop)range(start, stop)range(start, stop, step)


Parameters
Parameter	Description	Default
start	Starting value, inclusive	0
stop	Ending boundary, exclusive	Required
step	Difference between successive values	1
8.1 range(stop)
for i in range(5):    print(i)


Output:
0
1
2
3
4


Representation
range(5)

Start = 0
Stop  = 5
Step  = 1

Included values:

0 --> 1 --> 2 --> 3 --> 4

5 is excluded.


8.2 range(start, stop)
for i in range(1, 6):    print(i)


Output:
1
2
3
4
5


range(1, 6)

Start = 1
Stop  = 6
Step  = 1

1 --> 2 --> 3 --> 4 --> 5

6 is excluded.


8.3 range(start, stop, step)
for i in range(2, 11, 2):    print(i)


Output:
2
4
6
8
10


Mathematical representation
The successive values are:
\[
start+k\times step
\]

Where \(k\) begins at zero.

For a positive step, values must remain less than stop. For a negative step, values must remain greater than stop.
8.4 Interactive range simulator
Python range() simulator
Start

Stop

Step


for i in range(1, 11, 2):
    print(i)

Generated values1

3

5

7

9


Number of iterations5

Reset example
Experiment with positive steps, negative steps, equal boundaries and a zero step.
9. Forward and backward iteration
Forward iteration
for i in range(1, 6):    print(i)


1 --> 2 --> 3 --> 4 --> 5


Backward iteration
for i in range(5, 0, -1):    print(i)


Output:
5
4
3
2
1


5 --> 4 --> 3 --> 2 --> 1

Stop value 0 is excluded.


Backward iteration with a larger step
for i in range(10, 0, -2):    print(i)


Output:
10
8
6
4
2


Common range examples
Expression	Generated values
range(5)	0, 1, 2, 3, 4
range(1, 5)	1, 2, 3, 4
range(1, 6)	1, 2, 3, 4, 5
range(0, 10, 2)	0, 2, 4, 6, 8
range(5, 0, -1)	5, 4, 3, 2, 1
range(10, 0, -3)	10, 7, 4, 1
range(5, 5)	Empty
range(5, 1)	Empty
range(1, 5, -1)	Empty
range(1, 5, 0)	ValueError
10. Memory efficiency of range()
A range object does not store every integer in the represented sequence.
numbers = range(1000000)print(numbers)


Output:
range(0, 1000000)


Conceptual comparison
LIST
====

list(range(1000000))

+----------------------------------+
| 0, 1, 2, 3, 4, ... 999999       |
+----------------------------------+

Stores references to all elements.


RANGE
=====

range(1000000)

+-------------------+
| Start : 0         |
| Stop  : 1000000   |
| Step  : 1         |
+-------------------+

Represents the sequence compactly.


Complexity comparison
Operation	Time	Auxiliary space
Constructing range(n)	O(1)*	O(1)*
Creating list(range(n))	O(n)	O(n)
Iterating through range(n)	O(n)	O(1)*
* Under standard fixed-size integer assumptions.
Experiment
import sysa = range(1000000)b = list(range(1000000))print(sys.getsizeof(a))print(sys.getsizeof(b))


The list will generally consume substantially more direct memory.

Remember that sys.getsizeof() does not recursively measure all referenced objects.
11. Traversing strings
A string is iterable. Iterating over it produces successive one-character strings.
word = "PYTHON"for character in word:    print(character)


Output:
P
Y
T
H
O
N


Internal representation
String: "PYTHON"

Index:   0   1   2   3   4   5
       +---+---+---+---+---+---+
       | P | Y | T | H | O | N |
       +---+---+---+---+---+---+

Iteration 1 -> P
Iteration 2 -> Y
Iteration 3 -> T
Iteration 4 -> H
Iteration 5 -> O
Iteration 6 -> N


Counting vowels
word = "machinelearning"count = 0for character in word:    if character in "aeiou":        count += 1print(count)


Output:
7


Time complexity: O(n), where n is the string length.

Auxiliary space: O(1).

This is a common counting pattern in string-based DSA problems.
12. Traversing lists
Lists are among the most frequently traversed data structures in Python.
Method 1 — Direct element traversal
numbers = [10, 20, 30, 40]for number in numbers:    print(number)


Method 2 — Index-based traversal
numbers = [10, 20, 30, 40]for i in range(len(numbers)):    print(numbers[i])


Both produce the same output.
Comparison diagram
List:

Index:    0    1    2    3
       +----+----+----+----+
       | 10 | 20 | 30 | 40 |
       +----+----+----+----+


Direct traversal:

for number in numbers:

number = 10
number = 20
number = 30
number = 40


Index-based traversal:

for i in range(len(numbers)):

i = 0 --> numbers[0] = 10
i = 1 --> numbers[1] = 20
i = 2 --> numbers[2] = 30
i = 3 --> numbers[3] = 40


Direct traversal	Index-based traversal
Accesses elements directly	Accesses elements using indices
Generally more readable	Useful when positions matter
Suitable for counting and accumulation	Useful for swapping and indexed updates
for value in numbers	for i in range(len(numbers))
13. Traversing tuples
Tuples support ordinary iteration.
coordinates = (10, 20, 30)for coordinate in coordinates:    print(coordinate)


Output:
10
20
30


The fact that tuples are immutable does not prevent us from traversing them.
14. Traversing dictionaries
Dictionary traversal is extremely important in Python, DSA, backend engineering and AI/ML.

Consider:
student = {    "name": "Adhi",    "age": 21,    "marks": 90}


A. Traversing keys
for key in student:    print(key)


Output:
name
age
marks


By default, iterating over a dictionary produces its keys.

The following is also valid:
for key in student.keys():    print(key)


B. Traversing values
for value in student.values():    print(value)


Output:
Adhi
21
90


C. Traversing keys and values
for key, value in student.items():    print(key, value)


Output:
name Adhi
age 21
marks 90


Structural diagram
Dictionary
+---------+---------+
| Key     | Value   |
+---------+---------+
| name    | Adhi    |
| age     | 21      |
| marks   | 90      |
+---------+---------+

keys()
   |
   +--> name, age, marks

values()
   |
   +--> Adhi, 21, 90

items()
   |
   +--> ("name", "Adhi")
   +--> ("age", 21)
   +--> ("marks", 90)


Modern Python dictionaries preserve insertion order. This has been a language guarantee since Python 3.7.
15. Traversing sets
numbers = {10, 20, 30, 40}for number in numbers:    print(number)


A set can be traversed, but you should not depend on a particular iteration order.
Set
 |
 +-- Unique elements
 |
 +-- Supports iteration
 |
 +-- Does not support ordinary indexing
 |
 +-- No guaranteed iteration order


If sorted traversal is required:
for number in sorted(numbers):    print(number)


Output:
10
20
30
40


Sorting introduces additional computational and memory costs.
16. The enumerate() function
enumerate() is used when you need both the iteration count and the corresponding element.
Syntax
enumerate(iterable, start=0)


Traditional approach
names = ["Python", "DSA", "SQL"]for i in range(len(names)):    print(i, names[i])


Pythonic approach
for index, name in enumerate(names):    print(index, name)


Output:
0 Python
1 DSA
2 SQL


Internal working
Iterable:

["Python", "DSA", "SQL"]

           |
           v
       enumerate()
           |
           v

(0, "Python")
(1, "DSA")
(2, "SQL")

           |
           v
Unpack each pair

index = 0, name = "Python"
index = 1, name = "DSA"
index = 2, name = "SQL"


Custom starting number
for position, name in enumerate(names, start=1):    print(position, name)


Output:
1 Python
2 DSA
3 SQL


The start parameter changes the generated counter, not the actual indexing of the original collection.
DSA application — Finding matching indices
numbers = [10, 20, 30, 20]target = 20for index, number in enumerate(numbers):    if number == target:        print(index)


Output:
1
3


Professional recommendation: Prefer enumerate() over manually maintaining a counter when you need both the element and its position.
17. The zip() function
zip() combines corresponding elements from multiple iterables.
Syntax
zip(iterable1, iterable2, ...)


Example
names = ["Adhi", "Arjun", "Krishna"]marks = [90, 85, 95]for name, mark in zip(names, marks):    print(name, mark)


Output:
Adhi 90
Arjun 85
Krishna 95


Internal representation
names:   Adhi      Arjun      Krishna
           |          |          |
marks:    90         85         95
           |          |          |
           v          v          v

       (Adhi,90)  (Arjun,85)  (Krishna,95)

                    |
                    v
              zip iterator


Multiple iterables
names = ["Adhi", "Arjun"]python_marks = [90, 85]dsa_marks = [80, 95]for name, python, dsa in zip(    names, python_marks, dsa_marks):    print(name, python, dsa)


Output:
Adhi 90 80
Arjun 85 95


Different-length iterables
By default, zip() stops when the shortest iterable is exhausted.
a = [1, 2, 3]b = ["A", "B"]print(list(zip(a, b)))


Output:
[(1, 'A'), (2, 'B')]


a:    1       2       3
      |       |       |
b:    A       B       X
      |       |
      v       v

    (1,A)   (2,B)

Iteration stops.
Unpaired element 3 is omitted.


Strict zip
Python 3.10 introduced the strict=True option.
a = [1, 2, 3]b = ["A", "B"]print(list(zip(a, b, strict=True)))


This raises ValueError when the unequal lengths are detected during iteration.

This is especially useful when corresponding inputs must have matching lengths.
zip_longest()
If you need to retain elements from longer iterables:
from itertools import zip_longesta = [1, 2, 3]b = ["A", "B"]print(list(zip_longest(a, b, fillvalue=None)))


Output:
[(1, 'A'), (2, 'B'), (3, None)]


Priority: Learn ordinary zip() now. Treat zip_longest() as supplementary knowledge.
18. The reversed() function
reversed() provides a reverse iterator for supported objects.
numbers = [10, 20, 30, 40]for number in reversed(numbers):    print(number)


Output:
40
30
20
10


Diagram
Original list:

[10, 20, 30, 40]
              ^
              |
          Start here

Traversal:

40 --> 30 --> 20 --> 10


Three methods of reverse traversal
numbers = [10, 20, 30, 40]# Method 1: reversed()for number in reversed(numbers):    print(number)


# Method 2: Index-basedfor i in range(len(numbers) - 1, -1, -1):    print(numbers[i])


# Method 3: Slicingfor number in numbers[::-1]:    print(number)


Comparison
Method	Modifies original list?	Additional space
reversed(numbers)	No	O(1)
Reverse index traversal	No	O(1)
numbers[::-1]	No	O(n)
numbers.reverse()	Yes	O(1)
The complexity values apply to ordinary Python lists under standard assumptions.

reversed() is not supported by every iterable. For example, ordinary generators do not automatically support reverse traversal.
19. Unpacking inside for loops
Python supports unpacking elements directly into multiple loop variables.
students = [    ("Adhi", 90),    ("Arjun", 85),    ("Krishna", 95)]for name, marks in students:    print(name, marks)


Output:
Adhi 90
Arjun 85
Krishna 95


Internal working
students
|
+-- ("Adhi", 90)
|       |     |
|       v     v
|      name  marks
|
+-- ("Arjun", 85)
|       |      |
|       v      v
|      name   marks
|
+-- ("Krishna", 95)
        |       |
        v       v
       name    marks


This pattern is particularly common when processing dictionary items, database rows, coordinate pairs and structured datasets.
20. For loop variable scope
Unlike functions, a for loop does not create its own separate local scope.
for i in range(5):    print(i)print("Final i:", i)


Output:
0
1
2
3
4
Final i: 4


The name i remains bound to its final assigned value.
Important empty iterable case
for number in []:    print(number)print(number)


In a fresh scope where number has not previously been defined, this raises NameError.

The loop body never executes, so no value is assigned to the loop variable.
Modifying the loop variable
for i in range(3):    i = 100    print(i)


Output:
100
100
100


Assigning 100 to i does not change the underlying iterator's progress.
Iterator provides 0
        |
        v
i = 0
i = 100
Print 100
        |
        v
Iterator provides 1
        |
        v
i = 1
i = 100
Print 100
        |
        v
Iterator provides 2
        |
        v
i = 2
i = 100
Print 100


This differs from a counter-controlled while loop, where modifying the counter can directly affect termination.
21. Counters and accumulators using for loops
A. Counting elements
numbers = [10, 20, 30, 40]count = 0for number in numbers:    count += 1print(count)


Output:
4


B. Summing elements
numbers = [10, 20, 30, 40]total = 0for number in numbers:    total += numberprint(total)


Output:
100


Dry run
Iteration	Number	Previous total	Updated total
1	10	0	10
2	20	10	30
3	30	30	60
4	40	60	100
C. Product of elements
numbers = [2, 3, 4]product = 1for number in numbers:    product *= numberprint(product)


Output:
24


D. Counting matching elements
numbers = [10, 15, 20, 25, 30]count = 0for number in numbers:    if number % 2 == 0:        count += 1print(count)


Output:
3


Essential programming patterns
FOR LOOP PATTERNS
=================

Traversal
    |
    +-- Visit every element

Counting
    |
    +-- Count matching elements

Accumulation
    |
    +-- Maintain a running result

Filtering
    |
    +-- Select matching elements

Transformation
    |
    +-- Convert each element

Searching
    |
    +-- Find a target

Tracking
    |
    +-- Maintain maximum or minimum


These seven patterns are foundational for many DSA problems.
22. Modifying collections during iteration
This is an important Python debugging and interview topic.
A. Reassigning the loop variable
numbers = [1, 2, 3]for number in numbers:    number = number * 2print(numbers)


Output:
[1, 2, 3]


Reassigning the loop variable does not replace the corresponding list element.
Reference diagram
Before reassignment:

numbers[0] ----+
               +----> Integer 1
number --------+


After number = number * 2:

numbers[0] ---------> Integer 1

number -------------> Integer 2


Correct approach — Indexed modification
numbers = [1, 2, 3]for i in range(len(numbers)):    numbers[i] *= 2print(numbers)


Output:
[2, 4, 6]


B. Removing elements during iteration
Consider:
numbers = [2, 4, 6, 7]for number in numbers:    if number % 2 == 0:        numbers.remove(number)print(numbers)


Output:
[4, 7]


Why was 4 not removed?
Initial:

[2, 4, 6, 7]
 ^
Current element: 2

Remove 2:

[4, 6, 7]

Elements shift left.

Iterator advances:

[4, 6, 7]
    ^
Current element: 6

Element 4 was skipped.


Safer approach — Construct a new list
numbers = [2, 4, 6, 7]result = []for number in numbers:    if number % 2 != 0:        result.append(number)print(result)


Output:
[7]


Another option is iterating over a copy when modifying the original list is necessary.
for number in numbers.copy():    if number % 2 == 0:        numbers.remove(number)


The copy-and-remove approach may have quadratic time complexity because each removal can require searching and shifting elements.
C. Modifying dictionaries
Adding or deleting dictionary keys during iteration can raise RuntimeError or produce unreliable traversal behaviour.

A safer approach when deleting keys is:
student = {    "name": "Adhi",    "age": 21,    "marks": 90}for key in list(student):    if key == "age":        del student[key]


Here, iteration occurs over a separate list of keys.

Rule: Avoid changing the structure of a collection while traversing it unless you understand its iteration semantics.
23. For loop vs while loop
For loop
for i in range(1, 6):    print(i)


While loop
i = 1while i <= 5:    print(i)    i += 1


Both produce the same output.
Feature	For loop	While loop
Controlled by	Iterator	Condition
Manual state update	Usually unnecessary	Often required
Collection traversal	Preferred	Possible
Unknown iteration count	Supported through iterables	Often preferable for changing conditions
Infinite iteration	Possible	Possible
Counter management	Automatic with range()	Usually manual
Risk of forgetting counter update	Lower	Higher
DSA applications	Arrays, strings, hashing	Two pointers, binary search, linked lists
Decision guide
Need to repeat an operation?
            |
            v
Are you traversing an iterable
or repeating a known range?
            |
       +----+----+
       |         |
      Yes        No
       |         |
       v         v
     for      Does execution depend
     loop     on changing conditions?
                    |
               +----+----+
               |         |
              Yes        No
               |         |
               v         v
             while     Choose the
             loop      clearer approach


Neither loop is universally superior. Choose the one that expresses the algorithm most clearly.
24. Time and space complexity
A. Fixed number of iterations
for i in range(10):    print(i)


Time complexity: O(1), because the number of iterations is fixed independently of input size.
B. Linear iteration
for i in range(n):    print(i)


Time complexity: O(n).

Auxiliary space: O(1), excluding output and assuming fixed-size arithmetic.
C. Traversing an array
for number in numbers:    print(number)


For an array containing n elements:

Time complexity: O(n).

Auxiliary space: O(1).
D. Iterating with a larger step
for i in range(0, n, 5):    print(i)


Approximately \(n/5\) iterations.

Time complexity remains O(n).
E. Sequential loops
for i in range(n):    print(i)for j in range(m):    print(j)


Time complexity:
\[
O(n+m)
\]

If both loops execute n times:
\[
O(n+n)=O(n)
\]

  F. Nested loops — Introduction
for i in range(n):    for j in range(n):        print(i, j)


Time complexity:
\[
O(n^2)
\]

We will cover nested-loop complexity in detail during Lesson 2.6.

  Copyable comparison:
Input n     O(1)    log2(n)     O(n)     O(n²)
-------     ----    -------     ----     -----
   2          1        1          2         4
   4          1        2          4        16
   8          1        3          8        64
  16          1        4         16       256
  32          1        5         32      1024


Common iteration complexity table
Operation	Time	Auxiliary space
Iterate through a list	O(n)	O(1)
Iterate through a string	O(n)	O(1)
Iterate through range(n)	O(n)	O(1)
Iterate with enumerate()	O(n)	O(1)
Iterate through two inputs with zip()	O(min(n,m))	O(1)
Reverse list traversal using reversed()	O(n)	O(1)
Build a new list of n elements	O(n)	O(n)
Sort before traversal	O(n log n) worst case	O(n) worst case
These assume ordinary built-in collections, constant-time element operations and a constant number of iterables where applicable.
25. DSA applications
A. Finding the largest element
numbers = [-10, -20, -5, -30]largest = numbers[0]for number in numbers:    if number > largest:        largest = numberprint(largest)


Output:
-5


Dry run
Initial largest = -10

Element -10:
    -10 > -10 ? False

Element -20:
    -20 > -10 ? False

Element -5:
    -5 > -10 ? True
    largest = -5

Element -30:
    -30 > -5 ? False

Final largest = -5


Time complexity: O(n).

Auxiliary space: O(1).

This implementation assumes the list is non-empty. Empty input must be handled separately.
B. Linear search
numbers = [10, 20, 30, 40]target = 30position = -1for index, number in enumerate(numbers):    if number == target:        position = index        breakprint(position)


Output:
2


Complexity:
Case	Time
Target is the first element	O(1)
Target is the last element	O(n)
Target is absent	O(n)
Auxiliary space	O(1)
C. Frequency counting
numbers = [1, 2, 1, 3, 2, 1]frequency = {}for number in numbers:    frequency[number] = frequency.get(number, 0) + 1print(frequency)


Output:
{1: 3, 2: 2, 3: 1}


Dry run
Input: [1, 2, 1, 3, 2, 1]

Initially:
{}

Read 1:
{1: 1}

Read 2:
{1: 1, 2: 1}

Read 1:
{1: 2, 2: 1}

Read 3:
{1: 2, 2: 1, 3: 1}

Read 2:
{1: 2, 2: 2, 3: 1}

Read 1:
{1: 3, 2: 2, 3: 1}


Time complexity: O(n) average under normal hashing assumptions.

Auxiliary space: O(k), where k is the number of distinct elements.

This is one of the most important hashing patterns for DSA interviews.
D. Filtering an array
numbers = [10, 15, 20, 25, 30]even_numbers = []for number in numbers:    if number % 2 == 0:        even_numbers.append(number)print(even_numbers)


Output:
[10, 20, 30]


Input Array
[10, 15, 20, 25, 30]
          |
          v
Check each element
          |
          v
number % 2 == 0?
          |
     +----+----+
     |         |
    Yes        No
     |         |
   Append     Skip
     |
     v
Output: [10, 20, 30]


Time complexity: O(n).

Additional output space: O(k), where k is the number of matching elements.
26. Software engineering applications
A. Processing student records
students = [    {"name": "Adhi", "marks": 90},    {"name": "Arjun", "marks": 35},    {"name": "Krishna", "marks": 95}]for student in students:    if student["marks"] >= 40:        print(student["name"], "Pass")    else:        print(student["name"], "Fail")


Output:
Adhi Pass
Arjun Fail
Krishna Pass


B. Processing filenames
files = [    "report.pdf",    "notes.txt",    "data.csv",    "image.png"]for filename in files:    if filename.endswith(".csv"):        print("CSV file:", filename)


Output:
CSV file: data.csv


C. Processing order amounts
orders = [500, 1200, 750, 1500]total_revenue = 0for amount in orders:    total_revenue += amountprint("Total revenue:", total_revenue)


Output:
Total revenue: 3950


Real software additionally requires validation, exception handling, suitable financial representations and testing.
27. AI/ML applications
A. Dataset traversal
dataset = [    [25, 50000],    [30, 60000],    [35, 75000]]for age, salary in dataset:    print("Age:", age, "Salary:", salary)


Dataset representation
Dataset
+------+--------+
| Age  | Salary |
+------+--------+
| 25   | 50000  | --> Sample 1
| 30   | 60000  | --> Sample 2
| 35   | 75000  | --> Sample 3
+------+--------+

For loop processes each sample.


B. Mean squared error (MSE)
Mean squared error measures the average squared difference between actual and predicted numerical values.
\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2
\]

Python implementation
actual = [10, 20, 30]predicted = [12, 18, 33]total_error = 0for y, y_pred in zip(actual, predicted, strict=True):    error = (y - y_pred) ** 2    total_error += errormse = total_error / len(actual)print(mse)


Output:
5.666666666666667


Dry run
Actual	Predicted	Error	Squared error
10	12	-2	4
20	18	2	4
30	33	-3	9
\[
MSE=\frac{4+4+9}{3}=\frac{17}{3}
\]

Architecture
Actual values       Predicted values

[10, 20, 30]        [12, 18, 33]
       |                    |
       +---------+----------+
                 |
                 v
               zip()
                 |
                 v
        Compare each pair
                 |
                 v
          Square the error
                 |
                 v
           Accumulate errors
                 |
                 v
          Divide by sample count
                 |
                 v
             Final MSE


The example assumes a non-empty dataset and uses strict zip to reject unequal input lengths.
C. Classification accuracy
actual = [1, 0, 1, 1, 0]predicted = [1, 0, 0, 1, 0]correct = 0for y, y_pred in zip(actual, predicted, strict=True):    if y == y_pred:        correct += 1accuracy = correct / len(actual)print("Accuracy:", accuracy)


Output:
Accuracy: 0.8

  D. Machine learning training epochs
An epoch represents one complete pass through a training dataset, under the conventional training setup.
epochs = 5for epoch in range(epochs):    print("Training epoch:", epoch + 1)


Output:
Training epoch: 1
Training epoch: 2
Training epoch: 3
Training epoch: 4
Training epoch: 5


Training architecture
Initialize Model
       |
       v
For each epoch
       |
       +-- Process training batches
       |
       +-- Generate predictions
       |
       +-- Calculate loss
       |
       +-- Calculate gradients
       |
       +-- Update model parameters
       |
       +-- Evaluate performance
       |
       v
Next epoch
       |
       v
Trained Model


This is a conceptual training workflow. We will implement actual training loops during machine learning and deep learning.

For large numerical datasets, optimized NumPy or tensor operations are often preferable to element-by-element Python loops.
28. Common mistakes and debugging
Mistake	Consequence
Assuming range() includes the stop value	Off-by-one error
Using a zero step	ValueError
Incorrect step direction	Empty range
Forgetting the colon	SyntaxError
Incorrect indentation	Syntax or logical error
Iterating over an integer directly	TypeError
Reassigning an element variable expecting list modification	Original list remains unchanged
Removing list elements while traversing	Elements may be skipped
Assuming dictionary iteration returns values	Receives keys instead
Assuming set traversal is sorted	Unreliable ordering
Ignoring unequal lengths in zip()	Unpaired elements may be omitted
Accessing loop variables after empty iteration	Possible NameError
Assuming all for loops are O(n)	Incorrect complexity analysis
Mistake 1 — Iterating over a number
Incorrect:
for i in 5:    print(i)


Error:
TypeError: 'int' object is not iterable


Correct:
for i in range(5):    print(i)


Mistake 2 — Incorrect reverse range
for i in range(5, 0):    print(i)


This produces no output because the default step is positive.

Correct:
for i in range(5, 0, -1):    print(i)


Mistake 3 — Overwriting a built-in name
range = 10for i in range(5):    print(i)


This raises TypeError because range now refers to an integer instead of the built-in range type.
Debugging methodology
FOR LOOP DEBUGGING
==================

1. Verify that the object is iterable.
              |
              v
2. Check start, stop and step.
              |
              v
3. Predict the generated elements.
              |
              v
4. Trace loop variable assignments.
              |
              v
5. Check conditions inside the body.
              |
              v
6. Check collection modifications.
              |
              v
7. Test empty and boundary inputs.
              |
              v
8. Analyze time and space complexity.


29. GitHub-ready revision notes
Suggested filename: 06_for_loop.md
PYTHON FOR LOOP
===============================

1. DEFINITION

   A for loop traverses successive
   elements of an iterable.

2. SYNTAX

   for variable in iterable:
       statements

3. INTERNAL WORKING

   Iterable
       |
       v
   iter(iterable)
       |
       v
   Iterator
       |
       v
   next(iterator)
       |
       v
   Assign item and execute body
       |
       v
   Repeat until StopIteration

4. RANGE

   range(stop)
   range(start, stop)
   range(start, stop, step)

   Start is inclusive.
   Stop is exclusive.
   Default step is 1.
   Step cannot be zero.

5. TRAVERSAL

   for value in numbers:
       print(value)

6. INDEX-BASED TRAVERSAL

   for i in range(len(numbers)):
       print(numbers[i])

7. ENUMERATE

   for index, value in enumerate(numbers):
       print(index, value)

8. ZIP

   for a, b in zip(list1, list2):
       print(a, b)

   Stops at shortest iterable by default.

9. REVERSED

   for value in reversed(numbers):
       print(value)

10. DICTIONARY ITERATION

    for key in data:
        print(key)

    for value in data.values():
        print(value)

    for key, value in data.items():
        print(key, value)

11. COMMON PATTERNS

    - Traversal
    - Counting
    - Accumulation
    - Filtering
    - Searching
    - Transformation
    - Maximum/minimum tracking
    - Frequency counting

12. COMPLEXITY

    Fixed iteration count -> O(1)
    Traverse n elements   -> O(n)
    Sequential loops      -> O(n + m)
    Full nested loops     -> O(n * m)

13. BEST PRACTICES

    - Prefer direct element traversal
      when indices are unnecessary.

    - Use enumerate() for index and value.

    - Use zip() for parallel traversal.

    - Validate matching lengths when
      required.

    - Avoid unsafe collection changes
      during iteration.

    - Test empty collections.

    - Do not depend on set iteration order.

    - Choose the clearest loop structure.

    - Analyze complexity.


30. Independent coding exercise bank

      
Part 1: for-Loop Exercises (1–40)


Level 1 — Beginner (1–10)


1. Print numbers from 1 to N

python
n = 5
for i in range(1, n + 1):
    print(i, end=" ")
Use code with caution.

2. Print numbers from N to 1

python
n = 5
for i in range(n, 0, -1):
    print(i, end=" ")
Use code with caution.

3. Print even numbers from 1 to N

python
n = 10
for i in range(2, n + 1, 2):
    print(i, end=" ")
Use code with caution.

4. Print odd numbers from 1 to N

python
n = 10
for i in range(1, n + 1, 2):
    print(i, end=" ")
Use code with caution.

5. Print the multiplication table of a number

python
num = 6
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
Use code with caution.

6. Calculate the sum of natural numbers

python
n = 10
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)
Use code with caution.

7. Calculate the factorial of a number

python
n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Factorial:", fact)
Use code with caution.

8. Count numbers divisible by 3 and 5

python
n = 50
count = 0
for i in range(1, n + 1):
    if i % 3 == 0 and i % 5 == 0:
        count += 1
print("Count:", count)
Use code with caution.

9. Traverse a string character by character

python
text = "Python"
for ch in text:
    print(ch, end=" ")
Use code with caution.

10. Count vowels and consonants in an English word

python
word = "Programming"
vowels = consonants = 0
for ch in word.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1
print(f"Vowels: {vowels}, Consonants: {consonants}")
Use code with caution.

Level 2 — Collections (11–20)


11. Calculate the sum of list elements

python
nums = [10, 20, 30, 40]
total = 0
for n in nums:
    total += n
print("Sum:", total)
Use code with caution.

12. Calculate the average of list elements

python
nums = [10, 20, 30, 40]
total = 0
for n in nums:
    total += n
avg = total / len(nums) if nums else 0
print("Average:", avg)
Use code with caution.

13. Find the largest element without max()

python
nums = [14, 72, 35, 91, 28]
largest = nums[0]
for n in nums[1:]:
    if n > largest:
        largest = n
print("Largest:", largest)
Use code with caution.

14. Find the smallest element without min()

python
nums = [14, 72, 35, 91, 28]
smallest = nums[0]
for n in nums[1:]:
    if n < smallest:
        smallest = n
print("Smallest:", smallest)
Use code with caution.

15. Count positive, negative, and zero elements

python
nums = [4, -2, 0, 9, -7, 0, 3]
pos = neg = zero = 0
for n in nums:
    if n > 0:
        pos += 1
    elif n < 0:
        neg += 1
    else:
        zero += 1
print(f"Positive: {pos}, Negative: {neg}, Zero: {zero}")
Use code with caution.

16. Create a list containing only even numbers

python
nums = [1, 2, 3, 4, 5, 6]
evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
print("Evens:", evens)
Use code with caution.

17. Create a list containing the squares of each number

python
nums = [1, 2, 3, 4, 5]
squares = []
for n in nums:
    squares.append(n ** 2)
print("Squares:", squares)
Use code with caution.

18. Traverse a list in reverse order

python
nums = [10, 20, 30, 40]
for i in range(len(nums) - 1, -1, -1):
    print(nums[i], end=" ")
Use code with caution.

19. Print student names with their corresponding marks using zip()

python
names = ["Asha", "Vikram", "Neha"]
marks = [88, 92, 79]
for name, mark in zip(names, marks):
    print(f"{name}: {mark}")
Use code with caution.

20. Print list elements with their indices using enumerate()

python
fruits = ["Apple", "Banana", "Cherry"]
for idx, fruit in enumerate(fruits):
    print(f"Index {idx}: {fruit}")
Use code with caution.

Level 3 — DSA (21–30)


21. Implement linear search

python
arr = [15, 28, 34, 42, 59]
target = 42
found_idx = -1
for i, val in enumerate(arr):
    if val == target:
        found_idx = i
        break
print("Found at index:", found_idx)
Use code with caution.

22. Count occurrences of a target element

python
arr = [3, 5, 3, 8, 3, 1]
target = 3
count = 0
for val in arr:
    if val == target:
        count += 1
print("Count:", count)
Use code with caution.

23. Find the second-largest distinct element

python
arr = [10, 20, 4, 45, 99, 99]
first = second = None
for n in arr:
    if first is None or n > first:
        second = first
        first = n
    elif n != first and (second is None or n > second):
        second = n
print("Second largest:", second)
Use code with caution.

24. Build a frequency dictionary

python
items = ["a", "b", "a", "c", "b", "a"]
freq = {}
for item in items:
    freq[item] = freq.get(item, 0) + 1
print("Frequencies:", freq)
Use code with caution.

25. Find the first non-repeating character

python
s = "swiss"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

first_unique = None
for ch in s:
    if freq[ch] == 1:
        first_unique = ch
        break
print("First non-repeating:", first_unique)
Use code with caution.

26. Check whether an array is sorted

python
arr = [10, 20, 20, 35, 50]
is_sorted = True
for i in range(len(arr) - 1):
    if arr[i] > arr[i + 1]:
        is_sorted = False
        break
print("Is sorted:", is_sorted)
Use code with caution.

27. Find the intersection of two arrays

python
a = [1, 2, 2, 3, 4]
b = [2, 3, 5, 6]
set_b = set(b)
intersection = []
for x in a:
    if x in set_b and x not in intersection:
        intersection.append(x)
print("Intersection:", intersection)
Use code with caution.

28. Remove duplicate elements while preserving order

python
nums = [4, 2, 4, 5, 2, 3, 1]
seen = set()
unique = []
for n in nums:
    if n not in seen:
        seen.add(n)
        unique.append(n)
print("Unique:", unique)
Use code with caution.

29. Move all zero elements to the end of an array

python
arr = [0, 1, 0, 3, 12]
write_idx = 0
for read_idx in range(len(arr)):
    if arr[read_idx] != 0:
        arr[write_idx], arr[read_idx] = arr[read_idx], arr[write_idx]
        write_idx += 1
print("Zeros at end:", arr)
Use code with caution.

30. Find the missing number from a list containing distinct numbers in range 0 to N

python
nums = [3, 0, 1]
n = len(nums)
expected_sum = n * (n + 1) // 2
actual_sum = 0
for num in nums:
    actual_sum += num
print("Missing number:", expected_sum - actual_sum)
Use code with caution.

Level 4 — Practical Applications (31–40)


31. Build a student marks analyzer

python
marks = [78, 92, 45, 33, 88, 61]
passed = 0
highest = marks[0]
total = 0

for m in marks:
    total += m
    if m > highest:
        highest = m
    if m >= 40:
        passed += 1

print(f"Average: {total / len(marks):.2f}, Highest: {highest}, Passed: {passed}/{len(marks)}")
Use code with caution.

32. Calculate total revenue from order records

python
orders = [
    {"item": "Keyboard", "price": 1500, "qty": 2},
    {"item": "Mouse", "price": 700, "qty": 3},
    {"item": "Monitor", "price": 12000, "qty": 1},
]
revenue = 0
for order in orders:
    revenue += order["price"] * order["qty"]
print("Total Revenue:", revenue)
Use code with caution.

33. Count files belonging to different file extensions

python
files = ["report.pdf", "data.csv", "script.py", "notes.pdf", "model.py", "image.png"]
ext_counts = {}
for f in files:
    ext = f.rsplit(".", 1)[-1]
    ext_counts[ext] = ext_counts.get(ext, 0) + 1
print("Extension counts:", ext_counts)
Use code with caution.

34. Implement classification accuracy independently

python
y_true = [1, 0, 1, 1, 0, 1]
y_pred = [1, 0, 0, 1, 0, 1]
correct = 0
for actual, pred in zip(y_true, y_pred):
    if actual == pred:
        correct += 1
accuracy = correct / len(y_true)
print(f"Accuracy: {accuracy:.2%}")
Use code with caution.

35. Implement mean squared error (MSE) independently

python
y_true = [3.0, -0.5, 2.0, 7.0]
y_pred = [2.5, 0.0, 2.0, 8.0]
sq_error_sum = 0.0
for actual, pred in zip(y_true, y_pred):
    sq_error_sum += (actual - pred) ** 2
mse = sq_error_sum / len(y_true)
print("MSE:", mse)
Use code with caution.

36. Calculate the dot product of two numeric vectors

python
v1 = [2, 3, 4]
v2 = [5, 6, 7]
dot = 0
for a, b in zip(v1, v2):
    dot += a * b
print("Dot Product:", dot)
Use code with caution.

37. Calculate mean absolute error (MAE)

python
y_true = [10, 20, 30, 40]
y_pred = [12, 18, 33, 35]
abs_error_sum = 0.0
for actual, pred in zip(y_true, y_pred):
    abs_error_sum += abs(actual - pred)
mae = abs_error_sum / len(y_true)
print("MAE:", mae)
Use code with caution.

38. Filter invalid or missing dataset values

python
raw_data = [23.5, None, -999, 41.0, float("nan"), 18.2]
clean_data = []
for val in raw_data:
    if val is not None and val == val and val >= 0:  # val == val excludes NaN
        clean_data.append(val)
print("Clean Data:", clean_data)
Use code with caution.

39. Process structured student records

python
records = [
    ("Kiran", [80, 85, 90]),
    ("Meera", [95, 92, 96]),
    ("Rohan", [55, 60, 58]),
]
for name, scores in records:
    avg = sum(scores) / len(scores)
    status = "Distinction" if avg >= 85 else "Pass"
    print(f"{name}: Avg = {avg:.1f} ({status})")
Use code with caution.

40. Build a basic dataset summary (count, min, max, average)

python
data = [45, 12, 89, 34, 67, 23]
count = 0
minimum = maximum = data[0]
total = 0

for val in data:
    count += 1
    total += val
    if val < minimum:
        minimum = val
    if val > maximum:
        maximum = val

print(f"Count: {count}, Min: {minimum}, Max: {maximum}, Avg: {total / count:.2f}")
Use code with caution.

Part 2: for-Loop Competency Test (Questions 1–15)


Question 1
for i in range(5):
    print(i)
• Output:text
0
1
2
3
4
Use code with caution.
• Why: range(5) generates integers from 0 up to 4 (5 is excluded).

Question 2
for i in range(2, 10, 3):
    print(i)
• Output:text
2
5
8
Use code with caution.
• Why: Starts at 2, increments by 3, and stops before 10.

Question 3
for i in range(5, 0, -2):
    print(i)
• Output:text
5
3
1
Use code with caution.
• Why: Starts at 5, steps backward by -2, and stops before 0.

Question 4
for i in range(5, 1):
    print(i)
• What happens: Nothing is printed (the loop executes 0 times without error).
• Why: With the default positive step of +1, start (5) is already greater than stop (1), so range(5, 1) produces an empty sequence.

Question 5
for i in range(1, 5, 0):
    print(i)
• Error: ValueError: range() arg 3 must not be zero
• Why: A step size of 0 is forbidden because it would never advance toward the stop value.

Question 6
for i in range(3):
    i = 100
    print(i)
• Output:text
100
100
100
Use code with caution.
• Why: Reassigning i = 100 inside the loop body only rebinds the local variable i for that iteration; on the next iteration, the for loop automatically fetches the next value (1, then 2) from the range(3) iterator.

Question 7
numbers = [1, 2, 3]
for x in numbers:
    x *= 2
print(numbers)
• Output: [1, 2, 3]
• Why: x is a loop variable pointing to each immutable integer in numbers. x *= 2 rebinds x to a new integer without modifying the list elements in place.

Question 8
for i, x in enumerate(['A', 'B'], 1):
    print(i, x)
• Output:text
1 A
2 B
Use code with caution.
• Why: enumerate(['A', 'B'], 1) starts the index counter at 1 instead of 0.

Question 9
a = [1, 2, 3]
b = ['A', 'B']
print(list(zip(a, b)))
• Output: [(1, 'A'), (2, 'B')]
• Why: zip() stops as soon as the shortest input iterable (b, length 2) is exhausted, ignoring the leftover 3 in a.

Question 10
data = {'a': 10, 'b': 20}
for x in data:
    print(x)
• Output:text
a
b
Use code with caution.
• Why: Iterating directly over a dictionary yields its keys by default.

Question 11
total = 0
for i in range(1, 5):
    total += i
print(total)
• Output: 10
• Why: Sums 1 + 2 + 3 + 4 = 10 (5 is excluded by range(1, 5)).

Question 12
for i in range(4):
    pass
print(i)
• Output: 3
• Why: In Python, loop variables remain in scope after the loop ends, holding the final value assigned during iteration (3).

Question 13
numbers = [2, 4, 6, 7]
for x in numbers:
    if x % 2 == 0:
        numbers.remove(x)
print(numbers)
• Output: [4, 7]
• Why: Mutating a list while iterating over it shifts remaining elements left. At index 0, 2 is removed, so 4 shifts into index 0 and gets skipped when the iterator moves to index 1 (6).

Question 14
for i in range(n):
    print(i)
for j in range(n):
    print(j)
• Time Complexity: O(n)
• Why: Two sequential loops of n iterations each perform n + n = 2n operations, which simplifies to O(n).

Question 15
for i in range(n):
    for j in range(n):
        print(i, j)
• Time Complexity: O(n²)
• Why: For every one of the n outer iterations, the inner loop runs n times, resulting in n × n = n² total iterations.

 
Basic


1. What is a for loop in Python?

A for loop in Python is a sequence-based iteration construct (often called a "for-each" loop) that traverses elements of any iterable object—such as a list, tuple, string, dictionary, or range—one item at a time.

8. Explain the three forms of range().

• range(stop): Generates integers from 0 up to stop - 1 (step +1).
• range(start, stop): Generates integers from start up to stop - 1 (step +1).
• range(start, stop, step): Generates integers starting at start, advancing by step, stopping before reaching or crossing stop.

9. Why is the stop value excluded?

Half-open intervals ([start, stop)) align naturally with 0-based indexing: range(n) produces exactly n elements (0 through n - 1), len(range(start, stop)) equals stop - start, and adjacent ranges like range(0, k) and range(k, n) connect cleanly without overlap or gaps.

11. Can range() have a negative step?

Yes. Passing a negative step (e.g., range(10, 0, -1)) counts downward, provided start > stop; otherwise, it produces an empty sequence.

12. What happens when the step is zero?

Python raises a ValueError: range() arg 3 must not be zero, because a zero step would never progress toward stop.

Essential


2. Explain its internal execution.

Internally, for item in iterable: follows the iterator protocol:
1. Calls it = iter(iterable) once to obtain an iterator object.
2. Repeatedly calls next(it) before each iteration and binds the returned value to item.
3. Catches the StopIteration exception when items are exhausted and exits the loop cleanly.

3. What is an iterable?

An iterable is any object capable of returning its members one at a time—specifically any object that implements __iter__() (returning an iterator) or __getitem__() with sequential integer indices starting at 0 (e.g., list, str, dict, set, range).

4. What is an iterator?

An iterator is a stateful object representing a stream of data that implements both __iter__() (returning self) and __next__() (returning the next element or raising StopIteration when exhausted).

5. Differentiate iterable and iterator.

• Iterable: A data container or source you can loop over multiple times; calling iter(obj) creates a fresh iterator each time (e.g., nums = [1, 2, 3]).
• Iterator: A single-pass cursor over a stream that remembers its current position; once exhausted, it cannot be reset or reused. (Every iterator is an iterable, but not every iterable is an iterator.)

10. Does range() store all generated values?

No. range is a lazy sequence object that stores only its start, stop, and step attributes in memory—computing elements on demand in O(1) space regardless of how large the range is.

13. Differentiate for and while loops.

• for loop: Best for definite iteration over a known collection, sequence, or range where Python manages advancement automatically.
• while loop: Best for indefinite or condition-driven iteration (like sentinel input, convergence checks, or two-pointer algorithms) where the exact number of iterations is unknown upfront.

14. What is enumerate()?

enumerate(iterable, start=0) is a built-in lazy iterator that wraps an iterable and yields (index, element) tuples, eliminating manual index counters.

15. What is zip()?

zip(*iterables) is a built-in lazy iterator that aggregates elements from two or more iterables in parallel, yielding tuples of corresponding items ((a[0], b[0]), (a[1], b[1]), ...).

16. What happens when zip() inputs have unequal lengths?

By default (strict=False), zip() stops as soon as the shortest input iterable is exhausted, silently ignoring remaining elements in longer iterables.

18. Differentiate reversed() and reverse().

• reversed(seq): A built-in function that works on any reversible sequence (list, tuple, str, range) and returns a lazy reverse iterator without modifying the original object.
• list.reverse(): An in-place list method that reverses the list directly in memory and returns None.

19. How do you traverse dictionary keys and values?

• Keys only: for k in d: or for k in d.keys():
• Values only: for v in d.values():
• Key-value pairs together: for k, v in d.items():

22. Why is removing list elements during iteration risky?

Removing an item shifts all subsequent elements one index to the left while the loop's internal index counter still increments forward—causing the loop to skip over the element immediately following the deleted item.

23. How do you calculate loop complexity?

Multiply the number of iterations of nested loops (and add sequential loops), then express the dominant term in Big-O notation:
• Single loop over n items → O(n)
• Sequential loops (n + n) → O(n)
• Nested loops (n × n) → O(n²)
• Loop halving/doubling the space each step \(\rightarrow O(\log n)\)

Intermediate


6. What are iter() and next()?

• iter(obj): Built-in function that invokes obj.__iter__() to return an iterator for obj.
• next(iterator[, default]): Built-in function that invokes iterator.__next__() to retrieve the next item (or returns default instead of raising StopIteration when exhausted).

7. What is StopIteration?

StopIteration is a built-in exception raised by an iterator's __next__() method to signal that there are no further items to produce. Python's for loop and comprehensions catch it internally to end iteration gracefully.

17. What is zip(strict=True)?

Introduced in Python 3.10, zip(..., strict=True) enforces that all input iterables have the exact same length, raising a ValueError if one iterable finishes before the others instead of silently truncating data.

20. Does a for loop create a separate scope?

No. In Python, for loops (unlike functions or comprehensions) share the enclosing local/global scope—so the loop variable remains accessible after the loop finishes, holding its last assigned value.

21. What happens when you reassign the loop variable?

Reassigning the loop variable inside the loop body (e.g., i = 100) only rebinds that variable for the remainder of the current iteration; at the start of the next iteration, Python overwrites it with the next value pulled from the iterator.

Applied


24. How are loops used in ML training?

ML training uses nested loops: an outer epoch loop (for epoch in range(epochs):) passes over the entire dataset multiple times, and an inner mini-batch loop (for X_batch, y_batch in dataloader:) runs the forward pass, computes loss, performs backpropagation, and updates model weights per batch.

25. How can loops be used to build a frequency dictionary?

Traverse the sequence once in O(n) time and increment each item's count inside a dictionary using .get():
python
freq = {}
for item in items:
    freq[item] = freq.get(item, 0) + 1
Use code with caution.

                                  Competency completion tracker
For loop mastery tracker
0/15

[ ] Understand for loop syntax
[ ] Understand iterable and iterator fundamentals
[ ] Understand internal iteration
[ ] Master all three range() forms
[ ] Perform forward and backward traversal
[ ] Traverse strings and collections
[ ] Use enumerate() independently
[ ] Use zip() independently
[ ] Use reversed() independently
[ ] Understand loop variable scope
[ ] Understand collection modification risks
[ ] Differentiate for and while loops
[ ] Analyze time and space complexity
[ ] Implement essential DSA patterns
[ ] Pass independent competency assessment


  
1. Second-Largest Distinct Element (Without Sorting or max())

python
nums = [10, 20, 4, 45, 99, 99]

first = second = None
for n in nums:
    if first is None or n > first:
        second = first
        first = n
    elif n != first and (second is None or n > second):
        second = n

print("Second largest distinct:", second)  # 45
Use code with caution.

2. Frequency Dictionary for a List of Integers

python
nums = [4, 2, 4, 5, 2, 4, 1]

freq = {}
for n in nums:
    freq[n] = freq.get(n, 0) + 1

print("Frequency dictionary:", freq)  # {4: 3, 2: 2, 5: 1, 1: 1}
Use code with caution.

3. Check Whether a List is Sorted in Non-Decreasing Order

python
nums = [10, 20, 20, 35, 50]

is_sorted = True
for i in range(len(nums) - 1):
    if nums[i] > nums[i + 1]:
        is_sorted = False
        break

print("Is non-decreasing:", is_sorted)  # True
Use code with caution.

4. Mean Squared Error (MSE) for Two Non-Empty, Equal-Length Lists

python
y_true = [3.0, -0.5, 2.0, 7.0]
y_pred = [2.5, 0.0, 2.0, 8.0]

total_sq_error = 0.0
for actual, pred in zip(y_true, y_pred):
    total_sq_error += (actual - pred) ** 2

mse = total_sq_error / len(y_true)
print("MSE:", mse)  # 0.375
Use code with caution.


   For each problem, follow:
Understand Problem
        |
        v
Identify Inputs and Outputs
        |
        v
Develop Logic Independently
        |
        v
Dry Run
        |
        v
Write Python Code
        |
        v
Test Edge Cases
        |
        v
Analyze Complexity
        |
        v
Save to GitHub



   
Lesson 2.6 — Nested Loops in Python
ADHI | Topic 02 — Conditionals and Loops

Nested loops are extremely important for DSA, matrix operations, sorting algorithms, brute-force problem-solving, image processing and machine learning.

Understanding nested loops requires more than knowing their syntax. You must understand how iterations interact, how to develop logic, how to calculate complexity and when to optimize an algorithm.


   4. What is a nested loop?
A nested loop is a loop placed inside another loop.

The enclosing loop is called the outer loop, and the enclosed loop is called the inner loop.
Real-life intuition
Imagine a classroom containing three rows, with four students in each row.

To visit every student:
Classroom
|
+-- Row 1
|   +-- Student 1
|   +-- Student 2
|   +-- Student 3
|   +-- Student 4
|
+-- Row 2
|   +-- Student 1
|   +-- Student 2
|   +-- Student 3
|   +-- Student 4
|
+-- Row 3
    +-- Student 1
    +-- Student 2
    +-- Student 3
    +-- Student 4


The outer loop visits each row. The inner loop visits the students in the current row.

Total visits:
\[
3\times4=12
\]

Classification
NESTED LOOPS
==============================

Nested Loops
|
+-- Nested for loops
|   +-- for inside for
|
+-- Nested while loops
|   +-- while inside while
|
+-- Mixed nested loops
|   +-- for inside while
|   +-- while inside for
|
+-- Multiple levels
    +-- Three-level nesting
    +-- Four-level nesting
    +-- Further nesting


5. Nested for loops
Syntax
for outer_variable in outer_iterable:    for inner_variable in inner_iterable:        statements


Example
for i in range(1, 4):    for j in range(1, 3):        print(i, j)


Output:
1 1
1 2
2 1
2 2
3 1
3 2


Internal execution
Outer loop: i = 1
|
+-- Inner loop: j = 1
|   Output: 1 1
|
+-- Inner loop: j = 2
    Output: 1 2

Outer loop: i = 2
|
+-- Inner loop: j = 1
|   Output: 2 1
|
+-- Inner loop: j = 2
    Output: 2 2

Outer loop: i = 3
|
+-- Inner loop: j = 1
|   Output: 3 1
|
+-- Inner loop: j = 2
    Output: 3 2

Both loops complete.


Important principle
For each iteration of the outer loop, the inner loop runs through its iterable, unless interrupted by control-flow operations such as break, return or an exception.
6. Nested loop flowchart
                   START
                     |
                     v
              Outer iterator
                     |
                     v
          Next outer item? <---------------+
              /       \                    |
            Yes        No                  |
             |          |                  |
             v          v                  |
       Inner iterator   END                |
             |                             |
             v                             |
       Next inner item? <----------+       |
           /       \               |       |
         Yes        No ------------|-------+
          |                        |
          v                        |
      Execute body                 |
          |                        |
          +------------------------+


The inner iterable expression is evaluated each time execution reaches the inner for statement.

For a reusable iterable such as a list or range, this normally creates a fresh iterator. A previously created, exhausted iterator behaves differently.
7. Dry-run table
Consider:
for i in range(3):    for j in range(2):        print(i, j)


Execution	Outer variable i	Inner variable j	Output
1	0	0	0 0
2	0	1	0 1
3	1	0	1 0
4	1	1	1 1
5	2	0	2 0
6	2	1	2 1
Total inner-body executions:
\[
3\times2=6
\]

Interactive nested loop simulator

  8. Nested while loops
Syntax
outer_variable = initial_valuewhile outer_condition:    inner_variable = initial_value    while inner_condition:        statements        inner_update    outer_update


Example
i = 1while i <= 3:    j = 1    while j <= 2:        print(i, j)        j += 1    i += 1


Output:
1 1
1 2
2 1
2 2
3 1
3 2


Internal execution
Initialize i = 1
        |
        v
Check i <= 3
        |
        v
Initialize j = 1
        |
        v
Check j <= 2 <---------+
        |              |
        v              |
Print i, j             |
        |              |
        v              |
j += 1 ----------------+

When inner condition becomes false:
        |
        v
i += 1
        |
        v
Check outer condition again


Important: Resetting the inner counter
Consider this incorrect implementation:
i = 1j = 1while i <= 3:    while j <= 2:        print(i, j)        j += 1    i += 1


Output:
1 1
1 2


Why?

After the first outer iteration, j becomes 3. During the remaining outer iterations, the inner condition is already false.
Incorrect execution
Outer iteration 1:

i = 1
j = 1 --> Print
j = 2 --> Print
j = 3 --> Exit inner loop


Outer iteration 2:

i = 2
j = 3 --> Condition false


Outer iteration 3:

i = 3
j = 3 --> Condition false


Correct approach
Reset the inner counter inside the outer loop when the algorithm requires a complete inner traversal for every outer iteration.
i = 1while i <= 3:    j = 1    while j <= 2:        print(i, j)        j += 1    i += 1


However, some optimized algorithms intentionally do not reset the inner pointer. We will see this during two-pointer algorithms and sliding window.
9. Mixed nested loops
Python allows different loop types to be nested together.
A. For loop inside while loop
i = 1while i <= 3:    for j in range(1, 3):        print(i, j)    i += 1


Output:
1 1
1 2
2 1
2 2
3 1
3 2


B. While loop inside for loop
for i in range(1, 4):    j = 1    while j <= 2:        print(i, j)        j += 1


Both implementations produce the same output.
Choosing the loop type
Outer task involves iterable traversal?
                |
          +-----+-----+
          |           |
         Yes          No
          |           |
         for        while

Inner task involves a changing condition?
                |
          +-----+-----+
          |           |
         Yes          No
          |           |
        while        for


Choose the appropriate loop independently for each task.
10. Independent nested loops
Nested loops are independent when the inner iteration range does not depend on the current outer loop variable.
for i in range(3):    for j in range(4):        print(i, j)


Diagram
         j = 0   j = 1   j = 2   j = 3

i = 0     (0,0)   (0,1)   (0,2)   (0,3)

i = 1     (1,0)   (1,1)   (1,2)   (1,3)

i = 2     (2,0)   (2,1)   (2,2)   (2,3)


Total pairs = 3 * 4
            = 12


For an outer loop executing \(n\) times and an independent inner loop executing \(m\) times:
\[
T(n,m)=n\times m
\]

Time complexity:
\[
O(nm)
\]

If both loops execute \(n\) times:
\[
O(n^2)
\]

This assumes constant-time work inside the inner loop.
11. Dependent nested loops
Dependent nested loops occur when the inner loop's bounds depend on the current outer loop variable.
Example
for i in range(1, 5):    for j in range(i):        print(i, j)


Execution structure
i = 1
    j = 0

i = 2
    j = 0
    j = 1

i = 3
    j = 0
    j = 1
    j = 2

i = 4
    j = 0
    j = 1
    j = 2
    j = 3


Iteration count
Outer variable	Inner iterations
1	1
2	2
3	3
4	4
Total	10
For a general input \(n\):
\[
T(n)=1+2+3+\cdots+n
\]

Using the arithmetic progression formula:
\[
T(n)=\frac{n(n+1)}{2}
\]

Therefore:
\[
T(n)=\frac{n^2+n}{2}
\]

Ignoring lower-order terms and constant factors:
\[
\boxed{O(n^2)}
\]

Important interview concept
An inner loop that executes fewer iterations than the outer loop can still produce quadratic complexity.
12. Triangular iteration
Triangular iteration occurs when the number of inner iterations gradually increases or decreases.
Increasing triangular iteration
for i in range(1, 5):    for j in range(i):        print("*", end=" ")    print()


Output:
*
* *
* * *
* * * *


Decreasing triangular iteration
for i in range(4, 0, -1):    for j in range(i):        print("*", end=" ")    print()


Output:
* * * *
* * *
* *
*


Iteration diagrams
Increasing:

X
X X
X X X
X X X X


Decreasing:

X X X X
X X X
X X
X


Both execute:
\[
\frac{n(n+1)}{2}
\]

inner iterations.

We will cover pattern programming in greater depth during Lesson 2.9.
13. Cartesian products
A Cartesian product produces every possible ordered pair between two collections.

Suppose:
colors = ["Red", "Blue"]sizes = ["S", "M", "L"]


We want every color-size combination.
for color in colors:    for size in sizes:        print(color, size)


Output:
Red S
Red M
Red L
Blue S
Blue M
Blue L


Diagram
Colors               Sizes

Red ----------------> S
    ----------------> M
    ----------------> L

Blue ---------------> S
     ---------------> M
     ---------------> L


Total combinations:

2 colors * 3 sizes = 6


Mathematical definition
For two sets \(A\) and \(B\):
\[
A\times B=\{(a,b)\mid a\in A,\ b\in B\}
\]

If:
\[
|A|=n,\quad |B|=m
\]

Then:
\[
|A\times B|=nm
\]

Python alternative — itertools.product()
from itertools import productcolors = ["Red", "Blue"]sizes = ["S", "M", "L"]for color, size in product(colors, sizes):    print(color, size)


This provides a concise way to generate Cartesian products.

However, it does not eliminate the need to produce all combinations.

Time complexity remains O(nm) for generating all pairs, and itertools.product() also stores pools of its input elements internally.
14. Generating pairs from an array
Pair generation is fundamental for brute-force DSA algorithms.

Consider:
numbers = [10, 20, 30]


A. All ordered pairs, including self-pairs
for i in range(len(numbers)):    for j in range(len(numbers)):        print(numbers[i], numbers[j])


Output:
10 10
10 20
10 30
20 10
20 20
20 30
30 10
30 20
30 30


Total pairs:
\[
n^2
\]

B. Ordered pairs excluding self-pairs
for i in range(len(numbers)):    for j in range(len(numbers)):        if i != j:            print(numbers[i], numbers[j])


Output:
10 20
10 30
20 10
20 30
30 10
30 20


Total pairs:
\[
n(n-1)
\]

C. Unique index pairs
for i in range(len(numbers)):    for j in range(i + 1, len(numbers)):        print(numbers[i], numbers[j])


Output:
10 20
10 30
20 30


Total pairs:
\[
\frac{n(n-1)}{2}
\]

Pair generation comparison




EXCLUDING SELF-PAIRS

       j=0  j=1  j=2  j=3
i=0     -    X    X    X
i=1     X    -    X    X
i=2     X    X    -    X
i=3     X    X    X    -

Total: n(n-1)


UNIQUE INDEX PAIRS

       j=0  j=1  j=2  j=3
i=0     -    X    X    X
i=1     -    -    X    X
i=2     -    -    -    X
i=3     -    -    -    -

Total: n(n-1)/2


Unique index pairs do not necessarily mean unique value pairs. Duplicate elements can still produce duplicate value combinations.

This distinction is particularly important in Two Sum, Three Sum and duplicate-handling problems.
15. Two-dimensional lists and matrices
A matrix is a rectangular arrangement of elements in rows and columns.

In basic Python, matrices are commonly represented using nested lists.
matrix = [    [10, 20, 30],    [40, 50, 60],    [70, 80, 90]]


Memory and structure diagram
matrix
|
+-- Row 0 --> [10, 20, 30]
|
+-- Row 1 --> [40, 50, 60]
|
+-- Row 2 --> [70, 80, 90]


             Column
            0    1    2

Row 0      10   20   30

Row 1      40   50   60

Row 2      70   80   90


Accessing an element
print(matrix[1][2])


Output:
60


Syntax
matrix[row_index][column_index]

matrix[1][2]
       |  |
       |  +-- Column index
       |
       +----- Row index


16. Row-wise matrix traversal
Using direct traversal
for row in matrix:    for value in row:        print(value, end=" ")    print()


Output:
10 20 30
40 50 60
70 80 90


Using index-based traversal
for i in range(len(matrix)):    for j in range(len(matrix[i])):        print(matrix[i][j], end=" ")    print()


Traversal diagram
Row-wise traversal

10 --> 20 --> 30
               |
       +-------+
       |
       v
40 --> 50 --> 60
               |
       +-------+
       |
       v
70 --> 80 --> 90


For a rectangular matrix with \(r\) rows and \(c\) columns:
\[
O(rc)
\]

For an \(n\times n\) square matrix:
\[
O(n^2)
\]

For irregular nested lists, the traversal cost depends on the total number of elements across all rows.
17. Column-wise matrix traversal
matrix = [    [10, 20, 30],    [40, 50, 60],    [70, 80, 90]]rows = len(matrix)columns = len(matrix[0])for j in range(columns):    for i in range(rows):        print(matrix[i][j], end=" ")    print()


Output:
10 40 70
20 50 80
30 60 90


Comparison
ROW-WISE                  COLUMN-WISE

10 -> 20 -> 30            10    20    30
                           |     |     |
40 -> 50 -> 60             v     v     v
                          40    50    60
70 -> 80 -> 90             |     |     |
                           v     v     v
                          70    80    90


Both have O(rc) traversal time.

This column-wise implementation assumes a non-empty rectangular matrix. An empty matrix or irregular row lengths require additional handling.
18. Diagonal traversal
Consider a square matrix:
matrix = [    [1, 2, 3],    [4, 5, 6],    [7, 8, 9]]


Primary diagonal
[1]  2   3

 4  [5]  6

 7   8  [9]


Condition:

row_index == column_index


Efficient implementation
for i in range(len(matrix)):    print(matrix[i][i])


Output:
1
5
9


Secondary diagonal
 1   2  [3]

 4  [5]  6

[7]  8   9


Condition:

row_index + column_index == n - 1


n = len(matrix)for i in range(n):    print(matrix[i][n - 1 - i])


Output:
3
5
7


Time complexity: O(n).

Auxiliary space: O(1).
Optimization lesson
Do not use nested loops merely because the data is two-dimensional. When only diagonal elements are required, a single loop is sufficient.
19. Creating a matrix correctly
Incorrect approach — Shared row references
matrix = [[0] * 3] * 3matrix[0][0] = 1print(matrix)


Output:
[[1, 0, 0], [1, 0, 0], [1, 0, 0]]


Why?
Outer list

matrix[0] ----+
              |
matrix[1] ----+----> Same inner list [1, 0, 0]
              |
matrix[2] ----+


All three row references point to the same inner list.
Correct approach — Independent rows
matrix = []for i in range(3):    row = [0] * 3    matrix.append(row)matrix[0][0] = 1print(matrix)


Output:
[[1, 0, 0], [0, 0, 0], [0, 0, 0]]


matrix[0] ------> [1, 0, 0]

matrix[1] ------> [0, 0, 0]

matrix[2] ------> [0, 0, 0]

Each row is a separate object.


A concise alternative uses list comprehension:
matrix = [[0] * 3 for _ in range(3)]


Comprehensions will be covered in Topic 03 — Strings and Collections.
20. Three-level nested loops
A loop can be nested inside two other loops.
for i in range(2):    for j in range(2):        for k in range(2):            print(i, j, k)


Output:
0 0 0
0 0 1
0 1 0
0 1 1
1 0 0
1 0 1
1 1 0
1 1 1


Internal structure
i = 0
|
+-- j = 0
|   +-- k = 0
|   +-- k = 1
|
+-- j = 1
    +-- k = 0
    +-- k = 1

i = 1
|
+-- j = 0
|   +-- k = 0
|   +-- k = 1
|
+-- j = 1
    +-- k = 0
    +-- k = 1


Total executions:
\[
2\times2\times2=8
\]

If all three loops independently execute \(n\) times:
\[
T(n)=n^3
\]

Time complexity:
\[
O(n^3)
\]

Applications include triplet generation, brute-force Three Sum, elementary matrix multiplication and three-dimensional data processing.
21. Time complexity of nested loops
This is one of the most important sections for DSA interviews.
Case 1 — Constant inner loop
for i in range(n):    for j in range(10):        print(i, j)


\[
T(n)=10n
\]

Complexity: O(n).

Two nested loops do not automatically mean O(n²).
Case 2 — Independent linear loops
for i in range(n):    for j in range(n):        print(i, j)


\[
T(n)=n\times n=n^2
\]

Complexity: O(n²).
Case 3 — Different input sizes
for i in range(n):    for j in range(m):        print(i, j)


Complexity: O(nm).
Case 4 — Triangular loop
for i in range(n):    for j in range(i):        print(i, j)


\[
T(n)=0+1+2+\cdots+(n-1)
\]

\[
T(n)=\frac{n(n-1)}{2}
\]

Complexity: O(n²).
Case 5 — Linear outer, logarithmic inner
for i in range(n):    j = 1    while j <= n:        j *= 2


Outer iterations:
\[
n
\]

Inner iterations:
\[
\lfloor\log_2 n\rfloor+1
\]

Complexity:
\[
O(n\log n)
\]

Case 6 — Two logarithmic loops
i = 1while i <= n:    j = 1    while j <= n:        j *= 2    i *= 2


Complexity:
\[
O((\log n)^2)
\]

Case 7 — Geometrically growing outer loop
i = 1while i <= n:    for j in range(i):        print(i, j)    i *= 2


The inner iterations increase geometrically.
i = 1  --> 1 iteration
i = 2  --> 2 iterations
i = 4  --> 4 iterations
i = 8  --> 8 iterations
...


Total:
\[
1+2+4+8+\cdots+2^k
\]

Using the geometric series:
\[
T(n)=2^{k+1}-1
\]

Since \(2^k\leq n\):
\[
T(n)<2n
\]

Therefore, the complexity is O(n), not O(n log n).
Case 8 — Shared pointer across nested loops
j = 0for i in range(n):    while j < n:        j += 1


The inner pointer is not reset.

Although the inner loop is nested, j increases at most n times throughout the entire program.

Total work:
\[
O(n+n)=O(n)
\]

This idea is extremely important when analyzing sliding-window and two-pointer algorithms.
Complexity summary
Loop structure	Time complexity
Linear × constant	O(n)
Linear × linear	O(n²)
n × m	O(nm)
Triangular iteration	O(n²)
Three independent linear loops	O(n³)
Linear × logarithmic	O(n log n)
Logarithmic × logarithmic	O(log² n)
Geometrically growing inner work	O(n)
Shared monotonic pointer	O(n) in the example
These results assume appropriate input domains and constant-time elementary operations.
22. Interactive complexity comparison
Nested loop growth calculator
Input size (n)100

10
500
1,000




Linear
O(n)
100


Linear-logarithmic
O(n log n)
700


Triangular
O(n²)
4,950


Quadratic
O(n²)
10,000


Cubic
O(n³)
1,000,000


Bars use a logarithmic scale for readability. Counts represent illustrative loop patterns, not actual execution times.
Copyable complexity comparison
Input size    Linear    Quadratic    Cubic
----------    ------    ---------    ---------
10            10        100          1,000
100           100       10,000       1,000,000
1,000         1,000     1,000,000    1,000,000,000


This is why algorithm optimization matters for large datasets.
23. Space complexity of nested loops
Nested loops do not necessarily require additional memory proportional to the number of iterations.
Example A — Constant auxiliary space
count = 0for i in range(n):    for j in range(n):        count += 1


Time complexity: O(n²).

Auxiliary space: O(1), under standard fixed-size arithmetic assumptions.
Example B — Storing all pairs
pairs = []for i in range(n):    for j in range(n):        pairs.append((i, j))


Time complexity: O(n²).

Output space: O(n²).

Auxiliary space excluding the output: O(1).
Comparison
PROCESSING PAIRS
----------------

Generate one pair
        |
        v
Process it
        |
        v
Discard / continue

Additional working space: O(1)


STORING PAIRS
-------------

Generate pair
        |
        v
Store in list
        |
        v
Repeat for all pairs

Output space: O(n^2)


Always distinguish auxiliary space from output space when explaining complexity.
24. DSA application — Brute-force Two Sum
Problem
Given an array and a target, find two distinct indices whose values add up to the target.

Example:
Input:

numbers = [2, 7, 11, 15]
target = 9

Output:

[0, 1]

Explanation:

numbers[0] + numbers[1]
= 2 + 7
= 9


Brute-force approach
def two_sum(numbers, target):    for i in range(len(numbers)):        for j in range(i + 1, len(numbers)):            if numbers[i] + numbers[j] == target:                return [i, j]    return []


print(two_sum([2, 7, 11, 15], 9))


Output:
[0, 1]


Approach diagram
Array: [2, 7, 11, 15]

Index:  0  1   2   3

Step 1:

i = 0
j = 1

2 + 7 = 9

Target found.

Return [0, 1]


Complexity
Worst-case time: O(n²).

Auxiliary space: O(1), excluding the constant-sized result.
Optimization opportunity
For each element, instead of testing every remaining element, we can search for its complement using a dictionary.
Brute Force
    |
    +-- Generate every possible pair
    |
    +-- O(n^2) time


Hashing Approach
    |
    +-- Calculate complement
    |
    +-- Look up previously seen values
    |
    +-- O(n) average time
    |
    +-- O(n) auxiliary space


We will derive the optimized implementation independently during the hashing module.

Practice problem: LeetCode 1 — Two Sum
25. DSA application — Finding duplicate elements
Brute-force approach
numbers = [10, 20, 30, 20, 40]found = Falsefor i in range(len(numbers)):    for j in range(i + 1, len(numbers)):        if numbers[i] == numbers[j]:            found = Trueprint(found)


Output:
True


Complexity
Time: O(n²).

Auxiliary space: O(1).
Optimization
seen = set()found = Falsefor number in numbers:    if number in seen:        found = True        break    seen.add(number)print(found)


Time: O(n) average.

Auxiliary space: O(n).
Trade-off
Brute force
|
+-- Lower auxiliary memory
+-- More comparisons
+-- Quadratic time

Hashing
|
+-- Additional memory
+-- Faster average lookup
+-- Linear average time


Optimizing algorithms frequently involves a time-space trade-off.
26. DSA application — Bubble sort intuition
Bubble sort repeatedly compares adjacent elements and swaps them when they are in the wrong order.
numbers = [5, 3, 1, 4]n = len(numbers)for i in range(n - 1):    for j in range(n - 1 - i):        if numbers[j] > numbers[j + 1]:            numbers[j], numbers[j + 1] = (                numbers[j + 1],                numbers[j]            )print(numbers)


Output:
[1, 3, 4, 5]


Dry run
Initial:

[5, 3, 1, 4]


Pass 1:

[5, 3, 1, 4]
 ^  ^
 Swap

[3, 5, 1, 4]
    ^  ^
    Swap

[3, 1, 5, 4]
       ^  ^
       Swap

[3, 1, 4, 5]

Largest element reaches the end.


Pass 2:

[3, 1, 4, 5]
 ^  ^
 Swap

[1, 3, 4, 5]


Final result:

[1, 3, 4, 5]


This version performs quadratic work even on an already sorted array.

An optimized bubble sort can use a flag to detect whether any swaps occurred during a pass.

We will study sorting algorithms separately during DSA.
27. Software engineering applications
A. Processing nested records
departments = {    "Engineering": ["Adhi", "Arjun"],    "Marketing": ["Krishna", "Ravi"]}for department, employees in departments.items():    print(department)    for employee in employees:        print("  ", employee)


Output:
Engineering
   Adhi
   Arjun
Marketing
   Krishna
   Ravi


Structure
Organization
|
+-- Engineering
|   +-- Adhi
|   +-- Arjun
|
+-- Marketing
    +-- Krishna
    +-- Ravi


B. Processing orders and products
orders = [    {"id": 101, "prices": [100, 200]},    {"id": 102, "prices": [50, 150, 300]}]for order in orders:    total = 0    for price in order["prices"]:        total += price    print(order["id"], total)


Output:
101 300
102 500


Notice that total is reset for every order because each order needs an independent calculation.

If there are \(p\) orders and \(q\) total products across all orders, the traversal complexity is O(p + q), assuming constant-time processing per order and product.
28. AI/ML application — Dataset processing
A dataset can be represented as a two-dimensional list.
dataset = [    [25, 50000, 2],    [30, 60000, 5],    [35, 75000, 8]]for row in dataset:    for feature in row:        print(feature, end=" ")    print()


Dataset structure
DATASET
====================================

          Age    Salary    Experience

Sample 0   25     50000         2

Sample 1   30     60000         5

Sample 2   35     75000         8


Outer loop:
    Traverse samples.

Inner loop:
    Traverse features.


For \(n\) samples and \(d\) features:
\[
O(nd)
\]

Real-world numerical processing often uses NumPy or tensor libraries rather than explicit Python loops, but understanding the underlying computation is essential.
29. AI/ML application — Matrix multiplication
Matrix multiplication is foundational to linear algebra, neural networks and machine learning.

Consider:
Matrix A             Matrix B

[1  2]               [5  6]
[3  4]               [7  8]


The resulting matrix is:
\[
C=AB
\]

Mathematical operation
\[
C_{ij}=\sum_k A_{ik}B_{kj}
\]

Python implementation
A = [    [1, 2],    [3, 4]]B = [    [5, 6],    [7, 8]]rows = len(A)shared_dimension = len(B)columns = len(B[0])C = [[0] * columns for _ in range(rows)]for i in range(rows):    for j in range(columns):        for k in range(shared_dimension):            C[i][j] += A[i][k] * B[k][j]print(C)


Output:
[[19, 22], [43, 50]]


Calculation diagram
A = [1  2]       B = [5  6]
    [3  4]           [7  8]


C[0][0]:

Row 0 from A       Column 0 from B

[1, 2]             [5, 7]

1*5 + 2*7
= 5 + 14
= 19


C[0][1]:

1*6 + 2*8
= 22


C[1][0]:

3*5 + 4*7
= 43


C[1][1]:

3*6 + 4*8
= 50


Result:

[19  22]
[43  50]


Complexity
For matrices with dimensions \(m\times k\) and \(k\times n\):
\[
O(mkn)
\]

For two square \(n\times n\) matrices, this elementary algorithm requires O(n³) arithmetic operations.

The implementation assumes non-empty, rectangular matrices with compatible dimensions.
NumPy alternative
import numpy as npA = np.array([[1, 2], [3, 4]])B = np.array([[5, 6], [7, 8]])C = A @ Bprint(C)


Output:
[[19 22]
 [43 50]]


NumPy uses optimized numerical implementations. It can be substantially faster than ordinary Python loops, although the exact computational complexity depends on the underlying algorithm and library.

DO LATER: NumPy, broadcasting, vectorization, BLAS and advanced matrix multiplication.
30. AI/ML application — Epochs and batches
Deep learning training commonly uses nested loops.
epochs = 3batches = [    "Batch 1",    "Batch 2",    "Batch 3"]for epoch in range(epochs):    print("Epoch:", epoch + 1)    for batch in batches:        print("Processing", batch)


Training architecture
MODEL TRAINING
================================

Epoch 1
|
+-- Batch 1
|   +-- Forward pass
|   +-- Calculate loss
|   +-- Backpropagation
|   +-- Update parameters
|
+-- Batch 2
|
+-- Batch 3

Epoch 2
|
+-- Batch 1
+-- Batch 2
+-- Batch 3

Epoch 3
|
+-- Batch 1
+-- Batch 2
+-- Batch 3


If a model trains for \(E\) epochs and processes \(B\) batches per epoch:
\[
\text{Training steps}=E\times B
\]

Actual computational complexity also depends on model architecture, batch size, tensor dimensions and the cost of forward and backward computations.

This is a conceptual introduction. We will implement actual training loops during deep learning.
31. Optimization principles
A strong engineer does not automatically use nested loops whenever a problem involves multiple elements.

Before choosing nested loops, evaluate whether the computation can be reduced.
Problem
   |
   v
Develop correct brute-force solution
   |
   v
Analyze time and space complexity
   |
   v
Identify repeated or unnecessary work
   |
   v
Can a better algorithm be used?
   |
   +-- Hashing
   |
   +-- Sorting
   |
   +-- Two pointers
   |
   +-- Sliding window
   |
   +-- Prefix sums
   |
   +-- Binary search
   |
   +-- Mathematical formula
   |
   +-- Vectorized computation
   |
   v
Implement and verify optimization


Example — Redundant comparisons
for i in range(n):    for j in range(n):        if i != j:            process(i, j)


If process(i, j) is equivalent to process(j, i) and self-pairs are unnecessary:
for i in range(n):    for j in range(i + 1, n):        process(i, j)


This reduces the number of processed pairs but still has O(n²) asymptotic complexity.

Reducing constant factors is useful, but reducing algorithmic complexity generally has a greater impact at scale.
32. Common mistakes and debugging
Mistake	Consequence
Forgetting to reset an inner while counter	Missing iterations
Incorrect indentation	Incorrect loop structure
Using the same variable for both loops	Overwrites the outer binding
Incorrect inner loop boundary	Missing or additional iterations
Forgetting i + 1 in unique pair generation	Duplicate pairs or self-pairs
Assuming nested loops always mean O(n²)	Incorrect complexity
Incorrect row and column indices	Wrong results or IndexError
Assuming every matrix is square	Incorrect traversal
Ignoring empty matrices	Possible IndexError
Creating shared matrix rows	Unintended mutation
Unnecessary nesting	Poor performance
Reinitializing an accumulator incorrectly	Incorrect results
Mistake 1 — Reusing loop variables
for i in range(3):    for i in range(2):        print(i)    print("Outer:", i)


The inner loop rebinds the same name i, so its value after the inner loop no longer reliably represents the current outer item.

Use distinct names.
for i in range(3):    for j in range(2):        print(i, j)


Mistake 2 — Incorrect accumulator placement
for i in range(3):    total = 0    for j in range(3):        total += jprint(total)


Output:
3


If your objective is to accumulate across all iterations, initialize total outside both loops.
total = 0for i in range(3):    for j in range(3):        total += jprint(total)


Output:
9


The correct accumulator placement depends on the intended result.
Mistake 3 — Incorrect matrix indexing
for i in range(len(matrix)):    for j in range(len(matrix)):        print(matrix[i][j])


This may work for a square matrix but fail or omit elements for rectangular matrices.

Prefer:
for i in range(len(matrix)):    for j in range(len(matrix[i])):        print(matrix[i][j])


33. GitHub-ready revision notes
Suggested filename: 07_nested_loops.md
PYTHON NESTED LOOPS
====================================

1. DEFINITION

   A nested loop is a loop placed
   inside another loop.


2. TYPES

   - for inside for
   - while inside while
   - for inside while
   - while inside for
   - Multiple levels of nesting


3. BASIC SYNTAX

   for i in range(n):
       for j in range(m):
           statements


4. EXECUTION

   Outer iteration
          |
          v
   Execute inner loop
          |
          v
   Complete inner loop
          |
          v
   Next outer iteration


5. INDEPENDENT NESTED LOOPS

   for i in range(n):
       for j in range(m):
           statements

   Time: O(n * m)


6. DEPENDENT NESTED LOOPS

   for i in range(n):
       for j in range(i):
           statements

   Total iterations:

   n(n - 1) / 2

   Time: O(n^2)


7. UNIQUE INDEX PAIRS

   for i in range(n):
       for j in range(i + 1, n):
           statements

   Avoids self-pairs and reversed
   duplicates of index pairs.


8. MATRIX TRAVERSAL

   for row in matrix:
       for value in row:
           statements

   Time: O(rows * columns)
   for a rectangular matrix.


9. COMPLEXITY

   Linear x Constant:
       O(n)

   Linear x Linear:
       O(n^2)

   Linear x Logarithmic:
       O(n log n)

   Three full linear loops:
       O(n^3)

   Shared pointer:
       Can be O(n)


10. SPACE COMPLEXITY

    Processing elements without
    storing them can use O(1)
    auxiliary space.

    Storing all pairs requires
    O(n^2) output space.


11. APPLICATIONS

    - Pair generation
    - Matrix traversal
    - Sorting algorithms
    - Brute-force searching
    - Cartesian products
    - Dataset processing
    - Matrix multiplication
    - ML training epochs and batches


12. BEST PRACTICES

    - Use meaningful loop variables.
    - Reset inner counters when required.
    - Verify loop boundaries.
    - Check accumulator initialization.
    - Avoid unnecessary comparisons.
    - Test empty inputs.
    - Handle rectangular matrices.
    - Analyze actual iteration counts.
    - Optimize only after establishing
      correctness.

              
Level 1 — Fundamentals (1–10)


1. Print every pair (i, j) where both range from 1 to 5

python
for i in range(1, 6):
    for j in range(1, 6):
        print(f"({i}, {j})", end=" ")
    print()
Use code with caution.

2. Print multiplication tables from 1 to 10

python
for num in range(1, 11):
    for mult in range(1, 11):
        print(f"{num * mult:4}", end="")
    print()
Use code with caution.

3. Generate all combinations of three colors and four sizes

python
colors = ["Red", "Blue", "Green"]
sizes = ["S", "M", "L", "XL"]

for color in colors:
    for size in sizes:
        print(color, size)
Use code with caution.

4. Nested while loops producing a 3×4 grid of numbers

python
num = 1
r = 0
while r < 3:
    c = 0
    while c < 4:
        print(f"{num:3}", end="")
        num += 1
        c += 1
    print()
    r += 1
Use code with caution.

5. Convert a nested for loop into nested while loops

python
# Equivalent to: for i in range(3): for j in range(2): print(i, j)
i = 0
while i < 3:
    j = 0
    while j < 2:
        print(i, j)
        j += 1
    i += 1
Use code with caution.

6. Count the total executions of a nested loop

python
count = 0
for i in range(4):
    for j in range(5):
        count += 1
print("Total executions:", count)  # 20
Use code with caution.

7. Generate all ordered pairs from a list

python
items = [1, 2, 3]
for a in items:
    for b in items:
        print((a, b), end=" ")
Use code with caution.

8. Generate unique index pairs without self-pairs (i < j)

python
items = ["A", "B", "C", "D"]
n = len(items)
for i in range(n):
    for j in range(i + 1, n):
        print((i, j), end=" ")
Use code with caution.

9. Generate all triplets from a list using three loops

python
items = [1, 2, 3, 4]
n = len(items)
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            print((items[i], items[j], items[k]), end=" ")
Use code with caution.

10. Generate pairs whose sum is even

python
nums = [1, 2, 3, 4, 5]
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if (nums[i] + nums[j]) % 2 == 0:
            print((nums[i], nums[j]), end=" ")
Use code with caution.

Level 2 — Matrices (11–25)


11. Traverse a matrix row-wise

python
mat = [[1, 2, 3], [4, 5, 6]]
for row in mat:
    for val in row:
        print(val, end=" ")
Use code with caution.

12. Traverse a matrix column-wise

python
mat = [[1, 2, 3], [4, 5, 6]]
rows, cols = len(mat), len(mat[0])
for c in range(cols):
    for r in range(rows):
        print(mat[r][c], end=" ")
Use code with caution.

13. Calculate the sum of all matrix elements

python
mat = [[1, 2, 3], [4, 5, 6]]
total = 0
for row in mat:
    for val in row:
        total += val
print("Total:", total)
Use code with caution.

14. Find the largest matrix element

python
mat = [[12, 45, 7], [89, 23, 56]]
largest = mat[0][0]
for row in mat:
    for val in row:
        if val > largest:
            largest = val
print("Largest:", largest)
Use code with caution.

15. Calculate the sum of each row

python
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i, row in enumerate(mat):
    row_sum = 0
    for val in row:
        row_sum += val
    print(f"Row {i} sum:", row_sum)
Use code with caution.

16. Calculate the sum of each column

python
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rows, cols = len(mat), len(mat[0])
for c in range(cols):
    col_sum = 0
    for r in range(rows):
        col_sum += mat[r][c]
    print(f"Col {c} sum:", col_sum)
Use code with caution.

17. Calculate the primary diagonal sum

python
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
diag_sum = 0
for i in range(len(mat)):
    diag_sum += mat[i][i]
print("Primary diagonal sum:", diag_sum)  # 15
Use code with caution.

18. Calculate the secondary diagonal sum

python
mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(mat)
sec_sum = 0
for i in range(n):
    sec_sum += mat[i][n - 1 - i]
print("Secondary diagonal sum:", sec_sum)  # 15
Use code with caution.

19. Transpose a rectangular matrix

python
mat = [[1, 2, 3], [4, 5, 6]]
rows, cols = len(mat), len(mat[0])
transposed = [[0] * rows for _ in range(cols)]

for r in range(rows):
    for c in range(cols):
        transposed[c][r] = mat[r][c]
print("Transposed:", transposed)
Use code with caution.

20. Add two matrices with equal dimensions

python
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
rows, cols = len(A), len(A[0])
result = [[0] * cols for _ in range(rows)]

for r in range(rows):
    for c in range(cols):
        result[r][c] = A[r][c] + B[r][c]
print("Sum:", result)
Use code with caution.

21. Multiply two compatible matrices

python
A = [[1, 2, 3], [4, 5, 6]]       # 2x3
B = [[7, 8], [9, 10], [11, 12]]  # 3x2
rows_A, cols_A, cols_B = len(A), len(A[0]), len(B[0])
C = [[0] * cols_B for _ in range(rows_A)]

for i in range(rows_A):
    for j in range(cols_B):
        for k in range(cols_A):
            C[i][j] += A[i][k] * B[k][j]
print("Product:", C)
Use code with caution.

22. Search for an element in an unsorted matrix

python
mat = [[10, 25, 3], [42, 8, 19]]
target = 8
pos = None

for r in range(len(mat)):
    for c in range(len(mat[0])):
        if mat[r][c] == target:
            pos = (r, c)
            break
    if pos:
        break
print("Found at:", pos)
Use code with caution.

23. Count even and odd elements in a matrix

python
mat = [[1, 2, 3], [4, 5, 6]]
even = odd = 0
for row in mat:
    for val in row:
        if val % 2 == 0:
            even += 1
        else:
            odd += 1
print(f"Even: {even}, Odd: {odd}")
Use code with caution.

24. Create an identity matrix of size N

python
n = 4
identity = []
for r in range(n):
    row = []
    for c in range(n):
        row.append(1 if r == c else 0)
    identity.append(row)
print("Identity:", identity)
Use code with caution.

25. Find the row with the largest sum

python
mat = [[1, 2, 3], [10, 20, 5], [4, 5, 6]]
max_sum = float("-inf")
max_row_idx = -1

for i, row in enumerate(mat):
    curr_sum = 0
    for val in row:
        curr_sum += val
    if curr_sum > max_sum:
        max_sum = curr_sum
        max_row_idx = i
print(f"Row {max_row_idx} has largest sum: {max_sum}")
Use code with caution.

Level 3 — DSA (26–35)


26. Implement brute-force Two Sum

python
nums = [2, 7, 11, 15]
target = 9
pair = None
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            pair = (i, j)
            break
    if pair:
        break
print("Indices:", pair)
Use code with caution.

27. Count index pairs with a given sum

python
nums = [1, 5, 7, -1, 5]
target = 6
count = 0
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            count += 1
print("Pair count:", count)
Use code with caution.

28. Detect duplicates using nested loops

python
nums = [3, 1, 4, 2, 3]
has_dup = False
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == nums[j]:
            has_dup = True
            break
    if has_dup:
        break
print("Contains duplicate:", has_dup)
Use code with caution.

29. Find the intersection of two arrays using nested loops

python
a = [1, 2, 2, 3, 4]
b = [2, 3, 5]
inter = []
for x in a:
    for y in b:
        if x == y and x not in inter:
            inter.append(x)
print("Intersection:", inter)
Use code with caution.

30. Find triplets that sum to a given target

python
nums = [1, 2, 3, 4, 5, 6]
target = 10
n = len(nums)
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if nums[i] + nums[j] + nums[k] == target:
                print((nums[i], nums[j], nums[k]))
Use code with caution.

31. Implement bubble sort independently

python
arr = [64, 34, 25, 12, 22, 11, 90]
n = len(arr)
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    if not swapped:
        break
print("Bubble sorted:", arr)
Use code with caution.

32. Implement selection sort

python
arr = [64, 25, 12, 22, 11]
n = len(arr)
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
print("Selection sorted:", arr)
Use code with caution.

33. Find the maximum absolute difference between two array elements

python
arr = [2, 9, 1, 15, 6]
max_diff = 0
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        diff = abs(arr[i] - arr[j])
        if diff > max_diff:
            max_diff = diff
print("Max abs difference:", max_diff)
Use code with caution.

34. Count inversions in an array using brute force

python
arr = [2, 4, 1, 3, 5]
inversions = 0
for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] > arr[j]:
            inversions += 1
print("Inversions:", inversions)  # 3: (2,1), (4,1), (4,3)
Use code with caution.

35. Compare brute-force and hashing-based duplicate detection

python
nums = [4, 2, 7, 1, 9, 2]

# Brute-force: O(n^2) time, O(1) space
dup_bf = any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums)))

# Hashing: O(n) time, O(n) space
seen = set()
dup_hash = False
for x in nums:
    if x in seen:
        dup_hash = True
        break
    seen.add(x)

print(f"Brute-force: {dup_bf}, Hashing: {dup_hash}")
Use code with caution.

Level 4 — AI/ML & Software Applications (36–40)


36. Calculate feature-wise averages in a numerical dataset

python
dataset = [,  # [height, weight, age],
 ,
]
rows, cols = len(dataset), len(dataset[0])
feature_avgs = []

for c in range(cols):
    col_sum = 0
    for r in range(rows):
        col_sum += dataset[r][c]
    feature_avgs.append(col_sum / rows)

print("Feature averages:", feature_avgs)
Use code with caution.

37. Implement a pairwise Euclidean distance matrix

python
import math

points = [(0, 0), (3, 4), (6, 8)]
n = len(points)
dist_matrix = [[0.0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        sq_sum = 0.0
        for d in range(len(points[0])):
            sq_sum += (points[i][d] - points[j][d]) ** 2
        dist_matrix[i][j] = math.sqrt(sq_sum)

print("Distance matrix:", dist_matrix)
Use code with caution.

38. Implement a confusion matrix for binary classification

python
y_true = [1, 0, 1, 1, 0, 0, 1, 0]
y_pred = [1, 0, 0, 1, 1, 0, 1, 0]

# [[TN, FP], [FN, TP]]
cm = [[0, 0], [0, 0]]
for actual, pred in zip(y_true, y_pred):
    cm[actual][pred] += 1

print("Confusion Matrix [[TN, FP], [FN, TP]]:", cm)
Use code with caution.

39. Calculate total revenue for nested customer orders

python
customers = [
    {"name": "Amit", "orders": [{"price": 500, "qty": 2}, {"price": 1200, "qty": 1}]},
    {"name": "Sara", "orders": [{"price": 300, "qty": 4}]},
]
total_revenue = 0
for customer in customers:
    for order in customer["orders"]:
        total_revenue += order["price"] * order["qty"]
print("Total Revenue:", total_revenue)
Use code with caution.

40. Simulate model training using epochs and batches

python
dataset = list(range(10))
epochs = 3
batch_size = 4

for epoch in range(1, epochs + 1):
    batch_num = 0
    for start in range(0, len(dataset), batch_size):
        batch = dataset[start:start + batch_size]
        batch_num += 1
        print(f"Epoch {epoch} | Batch {batch_num}: {batch}")
Use code with caution.

Nested loops competency test
      
Question 1
for i in range(2):
    for j in range(3):
        print(i, j)
• Output:text
0 0
0 1
0 2
1 0
1 1
1 2
Use code with caution.
• Why: For each outer value i (0, 1), the inner loop runs completely through j (0, 1, 2).

Question 2
count = 0
for i in range(4):
    for j in range(i):
        count += 1
print(count)
• Output: 6
• Why: The inner loop runs 0 + 1 + 2 + 3 = 6 times total (for i = 0, 1, 2, 3).

Question 3
for i in range(3):
    for j in range(2):
        print('*', end='')
    print()
• Output (3×2 rectangle of asterisks):text
**
**
**
Use code with caution.
• Why: The inner loop prints 2 stars on the same line (end=''), and the outer print() moves to a new line 3 times.

Question 4
i = 0
j = 0
while i < 3:
    while j < 2:
        print(i, j)
        j += 1
    i += 1
• Output:text
0 0
0 1
Use code with caution.
• Why: j is initialized to 0 outside the outer while loop and is never reset. During i = 0, j increments to 2; for i = 1 and i = 2, while j < 2: is immediately False and skipped.

Question 5
for i in range(4):
    for j in range(i + 1, 4):
        print(i, j)
• Answer: 6 pairs ((0,1), (0,2), (0,3), (1,2), (1,3), (2,3))
• Why: j starts at i + 1, generating all unique index combinations \(\binom{4}{2} = \frac{4 \times 3}{2} = 6\).

Question 6
matrix = [[0] * 2] * 2
matrix[0][0] = 5
print(matrix)
• Output: [[5, 0], [5, 0]]
• Why: List multiplication (* 2) creates shallow copies of the inner list reference, so both rows point to the exact same list object in memory. Modifying matrix[0][0] updates both rows.

Question 7
for i in range(n):
    for j in range(5):
        pass
• Time Complexity: O(n)
• Why: The inner loop runs a fixed constant 5 times per outer iteration (5n operations), and constant factors drop in Big-O notation.

Question 8
for i in range(n):
    for j in range(i):
        pass
• Time Complexity: O(n²)
• Why: Total iterations equal \(0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}\), which simplifies to O(n²).

Question 9
for i in range(n):
    j = 1
    while j <= n:
        j *= 2
• Time Complexity: \(O(n \log n)\)
• Why: The outer loop runs n times, and for each outer step, the inner loop doubles j (j *= 2), taking \(\log_2(n)\) steps.

Question 10
i = 1
while i <= n:
    for j in range(i):
        pass
    i *= 2
• Time Complexity: O(n)
• Why: i doubles each outer iteration (\(1, 2, 4, 8, \dots, n\)), so the inner loop executes \(1 + 2 + 4 + \dots + n \approx 2n\) total operations, which simplifies to O(n).

Question 11
j = 0
for i in range(n):
    while j < n:
        j += 1
• Time Complexity: O(n)
• Why: j is never reset inside the for loop—it increments from 0 to n only once during the very first iteration (i = 0), and the while condition is immediately False for all subsequent i values (n + n = 2n → O(n)).

Question 12
matrix = [[1, 2], [3, 4]]
for j in range(2):
    for i in range(2):
        print(matrix[i][j])
• Output:text
1
3
2
4
Use code with caution.
• Why: j is the outer loop (column index) and i is the inner loop (row index), performing a column-wise traversal of [[1, 2], [3, 4]].



Basic


1. What is a nested loop?

A nested loop is a loop placed inside the body of another loop, where the inner loop runs to completion for each single iteration of the outer loop.

2. What are outer and inner loops?

• Outer loop: The enclosing loop that controls the slower-moving dimension (such as matrix rows or epochs).
• Inner loop: The nested loop inside it that runs all its iterations for every single step of the outer loop (such as matrix columns or mini-batches).

3. Can a while loop be nested inside a for loop?

Yes. Python allows any loop construct (for or while) to be nested inside any other loop construct (for inside while, while inside for, while inside while, or for inside for).

Essential


4. How many iterations occur in two independent loops of sizes n and m?

Exactly n × m total inner-body iterations, giving \(O(n \cdot m)\) time complexity.

5. Why should an inner while counter sometimes be reset?

Unlike a for loop that automatically re-initializes its iterator on every outer pass, a while loop variable persists across outer iterations. If you don't reset it (e.g., j = 0) at the start of each outer iteration, the inner while condition remains False after the first outer pass.

6. Differentiate independent and dependent nested loops.

• Independent nested loops: The inner loop's iteration count is fixed or depends only on m/n, not on the outer loop variable (e.g., for j in range(m):).
• Dependent nested loops: The inner loop's bounds depend directly on the current outer loop variable (e.g., for j in range(i): or for j in range(i + 1, n):).

8. Why is triangular iteration O(n²)?

Triangular iteration executes \(1 + 2 + 3 + \dots + (n - 1) = \frac{n(n - 1)}{2} = \frac{n^2 - n}{2}\) steps. Dropping constant coefficients (\(\frac{1}{2}\)) and lower-order terms (-n) leaves O(n²).

9. Do all nested loops have quadratic complexity?

No. Complexity depends on the inner bound and how variables step:
• Constant inner bound (range(5)) → O(n)
• Logarithmic inner step (j *= 2) \(\rightarrow O(n \log n)\)
• Shared monotonic pointer → O(n)

10. How can nested loops produce linear complexity?

• Fixed constant inner loop: for i in range(n): for j in range(10): runs 10n = O(n) times.
• Geometric outer growth with linear inner work: i doubles (1, 2, 4, ..., n) while inner runs i times \(\rightarrow 1 + 2 + 4 + \dots + n \approx 2n = O(n)\).
• Shared monotonic pointer: An inner while pointer advances forward from 0 to n across the entire outer loop without resetting → O(n) total steps.

13. How do you generate unique index pairs?

Start the inner loop one index ahead of the outer loop (j = i + 1) so self-pairs (i, i) and symmetric duplicates (j, i) are skipped:
python
for i in range(n):
    for j in range(i + 1, n):
        print(i, j)
Use code with caution.

14. Differentiate row-wise and column-wise traversal.

• Row-wise traversal: Outer loop iterates over row indices (r), inner loop iterates over column indices (c), reading matrix[r][c] horizontally left-to-right, top-to-bottom.
• Column-wise traversal: Outer loop iterates over column indices (c), inner loop iterates over row indices (r), reading matrix[r][c] vertically top-to-bottom, left-to-right.

15. What is the complexity of matrix traversal?

For an R × C matrix, visiting every cell once takes \(O(R \cdot C)\) time (or O(n²) for an n × n square matrix) and O(1) auxiliary space.

16. Why can [[0] * n] * n cause aliasing bugs?

List multiplication (* n) copies references, not independent inner lists. All n rows point to the exact same inner list object in memory, so modifying matrix[0][0] = 5 mutates column 0 across every row simultaneously. Use [[0] * n for _ in range(n)] instead.

21. Can nested loops have O(1) auxiliary space?

Yes. If the nested loops only use a fixed number of scalar variables (counters, accumulators, indices, or swaps in place) without allocating new containers that grow with input size, auxiliary space is O(1) regardless of time complexity.

22. What is the difference between output and auxiliary space?

• Auxiliary space: Extra temporary memory allocated by the algorithm during execution (counters, hash sets, recursion stack), excluding input and output.
• Output space: Memory required strictly to store and return the final requested result (e.g., an n × n result matrix).

Intermediate


7. What is triangular iteration?

Triangular iteration occurs when the inner loop's range shrinks or grows linearly with the outer index (e.g., for j in range(i + 1, n):), forming a triangular execution pattern of \(\frac{n(n-1)}{2}\) steps instead of a full n × n square.

11. How can nested loops produce logarithmic-squared complexity?

When both the outer and inner loop variables multiply or divide by a constant factor on every iteration (e.g., i doubles up to n in \(\log _{2}n\) steps, and for each i, j doubles up to n in \(\log _{2}n\) steps), total work is \(\log_2 n \times \log_2 n = \mathbf{O(\log^2 n)}\).

12. What is a Cartesian product?

The Cartesian product A × B of two collections is the set of all possible ordered pairs (a, b) formed by pairing every element a ∈ A with every element b ∈ B (size \(\vert{}A\vert{} \times \vert{}B\vert{}\)).

17. How do you traverse a matrix diagonal efficiently?

Use a single loop of O(n) time instead of an O(n²) nested loop with an if r == c check:
• Primary diagonal: for i in range(n): val = mat[i][i]
• Secondary diagonal: for i in range(n): val = mat[i][n - 1 - i]

23. How do you analyze nested loops with dependent bounds?

Write the exact summation of inner iterations as a function of the outer index i (e.g., \(\sum_{i=0}^{n-1} i\)), evaluate the closed-form algebraic formula (such as arithmetic series \(\frac{n(n-1)}{2}\) or geometric series 2n - 1), and keep only the dominant asymptotic term.

Applied & Advanced


18. What is the complexity of elementary matrix multiplication?

Multiplying an m × k matrix by a k × n matrix using three nested loops requires \(O(m \cdot k \cdot n)\) time (or O(n³) for two n × n matrices) and O(1) auxiliary space (excluding the \(O(m \cdot n)\) output matrix).

19. How do you optimize brute-force pair searching?

• Hashing (set / dict): Store seen values or indices in a hash table to find complements in a single pass—reducing O(n²) time to O(n) time using O(n) space (e.g., Two Sum).
• Sorting + Two Pointers: Sort the array in \(O(n \log n)\) and move left and right pointers inward in O(n) time with O(1) auxiliary space.

20. How are nested loops used in ML training?

Training loops nest a mini-batch loop inside an epoch loop (and sometimes a layer/feature loop inside forward/backward passes)—iterating across multiple epochs while processing slices of training data per batch to update model weights.

24. Why can a shared monotonic pointer reduce total iterations?

In techniques like sliding window or two pointers, a shared index variable only moves forward from 0 to n and never moves backward or resets. Because it can increment at most n times across the entire lifetime of the outer loop, amortized work is O(n) + O(n) = O(n) rather than O(n²).

25. How do you identify unnecessary nested loops?

Look for inner loops that:
• Repeatedly scan an array to check membership or find a complement (replace with a set or dict lookup in O(1)).
• Recompute sums or counts over overlapping subarrays from scratch (replace with prefix sums or a sliding window).
• Scan an entire 2D grid just to visit a single row, column, or diagonal (replace with direct single-index addressing).

38. Your immediate MUST-DO tasks
    
. Generate Unique Index Pairs (No Self-Pairs)

Starting the inner loop at i + 1 ensures \(i < j\), automatically skipping self-pairs (i, i) and reverse duplicates (j, i).
python
def unique_index_pairs(items):
    n = len(items)
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            pairs.append((i, j))
    return pairs

# Example usage
data = ["A", "B", "C", "D"]
print("Unique index pairs:", unique_index_pairs(data))
# Output: [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
Use code with caution.

2. Calculate Each Matrix Row's Sum (Square & Rectangular)

Using nested loops handles any rectangular (\(R \times C\)) or square (\(N \times N\)) matrix without assuming equal row and column counts.
python
def row_sums(matrix):
    sums = []
    for row in matrix:
        total = 0
        for val in row:
            total += val
        sums.append(total)
    return sums

# Test 1: Square matrix (3x3)
square_mat = [,
 ,
    [7, 8, 9]
]
print("Square row sums:", row_sums(square_mat))  # [6, 15, 24]

# Test 2: Rectangular matrix (2x4)
rect_mat = [,
    [5, 15, 25, 35]
]
print("Rectangular row sums:", row_sums(rect_mat))  # [100, 80]
Use code with caution.

3. Brute-Force Two Sum (Handles Duplicates, Missing Targets & Empty Input)

Checking j from i + 1 to n - 1 guarantees distinct indices even when duplicate values exist (e.g., [3, 3] with target 6), and safely returns None for empty lists or missing targets.
python
def two_sum_brute_force(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None

# Edge-case tests
print("Duplicate values:", two_sum_brute_force([3, 3], 6))          # (0, 1)
print("Standard case:   ", two_sum_brute_force([2, 7, 11, 15], 9))  # (0, 1)
print("Missing target:  ", two_sum_brute_force([1, 2, 3], 10))      # None
print("Empty input:     ", two_sum_brute_force([], 5))              # None
Use code with caution.

4. Nested Loop Complexity Summary (Quick Check-Off Reference)


Case	Loop Pattern	Total Operations	Time Complexity
Linear	Outer runs \(n\) times; inner runs a fixed constant \(k\) times (or shared monotonic pointer)	\(k \cdot n\)	\(O(n)\)
Quadratic	Both outer and inner loops run independently up to \(n\)	\(n \times n = n^2\)	\(O(n^2)\)
Triangular	Inner bound depends on outer index (range(i) or range(i + 1, n))	\(\frac{n(n-1)}{2}\)	\(O(n^2)\)
Logarithmic	Outer runs \(n\) times; inner multiplies/divides by a constant (j *= 2)	\(n \cdot \log_2 n\)	\(O(n \log n)\)

                                                                                                                                                                                                                                                                  
   39. Competency completion criteria
Nested loops mastery tracker

0/13

[ ] Understand outer and inner loop execution
[ ] Implement nested for and while loops
[ ] Perform independent dry runs
[ ] Understand independent and dependent loops
[ ] Generate unique index pairs
[ ] Understand triangular iteration
[ ] Traverse rectangular matrices
[ ] Understand shared-row aliasing
[ ] Analyze nested loop time complexity
[ ] Analyze auxiliary and output space
[ ] Understand brute force and optimization
[ ] Complete independent coding tasks
[ ] Pass competency assessment
==========================================================================================================================================
                                                                                                                                                                                                                                                                  
