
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
  
