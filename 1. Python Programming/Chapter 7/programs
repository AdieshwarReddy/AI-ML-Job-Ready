Program 1

Program Statement:
A Python program to create an integer type array.
Python Program:
python
# Creating an array
import array
a = array.array('i', [5, 6, 7, 8])

print('The array elements are: ')
for element in a:
    print(element)

Output :
The array elements are: 
5
6
7
8


Program 2

Program Statement:
A Python program to create an integer type array (using from array import *).
Python Program:

# Creating an array v2.0
from array import *
a = array('i', [5, 6, 7, 8])

print('The array elements are: ')
for element in a:
    print(element)


Output :
The array elements are: 
5
6
7
8



Program 3

Program Statement:
A Python program to create an array with a group of characters.

# Creating an array with characters
from array import *
arr = array('u', ['a', 'b', 'c', 'd', 'e'])

print('The array elements are: ')
for ch in arr:
    print(ch)


Output :
C:\>python arr.py
The array elements are: 
a
b
c
d
e


Program 4

Program Statement:
A Python program to create one array from another array.
Python Program:

# Creating one array from another array
from array import *
arr1 = array('d', [1.5, 2.5, 3.5, 4])

# Use same type code and multiply each element of arr1 with 3
arr2 = array(arr1.typecode, (a * 3 for a in arr1))

print('The arr2 elements are: ')
for i in arr2:
    print(i)

Output :
C:\>python arr.py
The arr2 elements are: 
4.5
7.5
10.5
12.0



Program 5

Program Statement:
A Python program to retrieve the elements of an array using array index.
Python Program:
python
# Accessing elements of an array using index
from array import *
x = array('i', [10, 20, 30, 40, 50])

# Find number of elements in the array
n = len(x)

# Display array elements using indexing
for i in range(n):  # Repeat from 0 to n-1
    print(x[i], end=' ')

Output :
C:\>python arr.py
10 20 30 40 50




Program 6

Program Statement:
A Python program to retrieve elements of an array using a while loop.
Python Program:

# Accessing elements of an array using index v2.0
from array import *
x = array('i', [10, 20, 30, 40, 50])

# Find number of elements in the array
n = len(x)

# Display array elements using indexing
i = 0
while i < n:
    print(x[i], end=' ')
    i += 1

Output :
C:\>python arr.py
10 20 30 40 50



Program 7

Program Statement:
A Python program that helps to know the effects of slicing operations on an array.
Python Program:

# Operations on arrays - slicing
from array import *
x = array('i', [10, 20, 30, 40, 50, 60, 70])

# Create array y with elements from 1st to 3rd from x
y = x[1:4]
print(y)

# Create array y with elements from 0th till the last element in x
y = x[0:]
print(y)

# Create array y with elements from 0th to 3rd from x
y = x[:4]
print(y)

# Create array y with last 4 elements from x
y = x[-4:]
print(y)

# Create y with last 4th element and with 3 [-4-(-1)=-3] elements towards right
y = x[-4:-1]
print(y)

# Create y with 0th to 7th elements from x with stride 2
# Stride 2 means, after 0th element, retrieve every 2nd element from x
y = x[0:7:2]
print(y)


Output :
C:\>python arr.py
array('i', [20, 30, 40])
array('i', [10, 20, 30, 40, 50, 60, 70])
array('i', [10, 20, 30, 40])
array('i', [40, 50, 60, 70])
array('i', [40, 50, 60])
array('i', [10, 30, 50, 70])




Program 8

Program Statement:
A Python program to retrieve and display only a range of elements from an array using slicing.
Python Program:

# Using slicing to display elements of an array
from array import *
x = array('i', [10, 20, 30, 40, 50, 60, 70])

# Display elements from 2nd to 4th only
for i in x[2:5]:
    print(i)


Output :
C:\>python arr.py
30
40
50




Program 9

Program Statement:
A Python program to understand various methods of the array class.
Python Program:


# Operations on arrays
from array import *

# Create an array with int values
arr = array('i', [10, 20, 30, 40, 50])
print('Original array:', arr)

# Append 30 and 60 to the array arr
arr.append(30)
arr.append(60)
print('After appending 30 and 60:', arr)

# Insert 99 at position number 1 in arr
arr.insert(1, 99)
print('After inserting 99 in 1st position:', arr)

# Remove an element from arr
arr.remove(20)
print('After removing 20:', arr)

# Remove last element using pop() method
n = arr.pop()
print('Array after using pop():', arr)
print('Popped element:', n)

# Finding position of element using index() method
n = arr.index(30)
print('First occurrence of element 30 is at:', n)

# Convert an array into a list using tolist() method
lst = arr.tolist()
print('List:', lst)
print('Array:', arr)


Output :
C:\>python arr.py
Original array: array('i', [10, 20, 30, 40, 50])
After appending 30 and 60: array('i', [10, 20, 30, 40, 50, 30, 60])
After inserting 99 in 1st position: array('i', [10, 99, 20, 30, 40, 50, 30, 60])
After removing 20: array('i', [10, 99, 30, 40, 50, 30, 60])
Array after using pop(): array('i', [10, 99, 30, 40, 50, 30])
Popped element: 60
First occurrence of element 30 is at: 2
List: [10, 99, 30, 40, 50, 30]
Array: array('i', [10, 99, 30, 40, 50, 30])

Program 10

Program Statement:
A Python program to store a student's marks into an array and find the total marks and percentage of marks.
Python Program:

# Storing student's marks into an array and finding total and percentage
from array import *

# Accept marks as a string
str = input('Enter marks: ').split(' ')

# Store the marks into 'marks' array
marks = array('i', [int(num) for num in str])

# Display the marks and find total
sum = 0
for x in marks:
    print(x)
    sum += x
print('Total marks:', sum)

# Display percentage
n = len(marks)  # n = no. of elements in marks array
percent = sum / n
print('Percentage:', percent)

Output :
C:\>python arr.py
Enter marks: 50 56 75 67 45
50
56
75
67
45
Total marks: 293
Percentage: 58.6



Program 11

Program Statement:
A Python program to sort the array elements using the bubble sort technique.
Python Program:

# Sorting an array using Bubble sort technique
from array import *

# Create an empty array to store integers
x = array('i', [])

# Store elements into the array x
print('How many elements? ', end='')
n = int(input())  # Accept input into n

for i in range(n):  # Repeat for n times
    print('Enter element: ', end='')
    x.append(int(input()))  # Add the element to the array x

print('Original array:', x)

# Bubble sort
flag = False  # When swapping is done, flag becomes True
for i in range(n - 1):  # i is from 0 to n-1
    for j in range(n - 1 - i):  # j is from 0 to one element lesser than i
        if x[j] > x[j + 1]:  # If 1st element is bigger than the 2nd
            t = x[j]  # Swap j and j+1 elements
            x[j] = x[j + 1]
            x[j + 1] = t
            flag = True  # Swapping done, hence flag is True
    if flag == False:  # No swapping means array is in sorted order
        break  # Come out of outer loop
    else:
        flag = False  # Assign initial value to flag

print('Sorted array:', x)

Output :
C:\>python arr.py
How many elements? 5
Enter element: 40
Enter element: 20
Enter element: 50
Enter element: 10
Enter element: 30
Original array: array('i', [40, 20, 50, 10, 30])
Sorted array: array('i', [10, 20, 30, 40, 50])



Program 12

Program Statement:
A Python program to search for the position of an element in an array using sequential search.
Python Program:


# Searching an array for an element
from array import *

# Create an empty array to store integers
x = array('i', [])

# Store elements into the array x
print('How many elements? ', end='')
n = int(input())  # Accept input into n

for i in range(n):  # Repeat for n times
    print('Enter element: ', end='')
    x.append(int(input()))  # Add the element to the array x

print('Original array:', x)

print('Enter element to search: ', end='')
s = int(input())  # Accept element to be searched

# Linear search or sequential search
flag = False  # This becomes True if element is found

for i in range(len(x)):  # Repeat from 0 to no. of elements
    if s == x[i]:
        print('Found at Position=', i + 1)
        flag = True

if flag == False:
    print('Not found in the array')


Output :
C:\>python arr.py
How many elements? 5
Enter element: 20
Enter element: 40
Enter element: 20
Enter element: 55
Enter element: 10
Original array: array('i', [20, 40, 20, 55, 10])
Enter element to search: 20
Found at Position= 1
Found at Position= 3



Program 13

Program Statement:
A Python program to search for the position of an element in an array using the index() method.
Python Program:


# Searching an array for an element - v2.0
from array import *

# Create an empty array to store integers
x = array('i', [])

# Store elements into the array x
print('How many elements? ', end='')
n = int(input())  # Accept input into n

for i in range(n):  # Repeat for n times
    print('Enter element: ', end='')
    x.append(int(input()))  # Add the element to the array x

print('Original array:', x)

print('Enter element to search: ', end='')
s = int(input())  # Accept element to be searched

# index() method gives the location of the element in the array
try:
    pos = x.index(s)
    print('Found at Position=', pos + 1)
except ValueError:  # If element not found then ValueError will rise
    print('Not found in the array')


Output :
C:\>python arr.py
How many elements? 5
Enter element: 20
Enter element: 40
Enter element: 20
Enter element: 55
Enter element: 10
Original array: array('i', [20, 40, 20, 55, 10])
Enter element to search: 20
Found at Position= 1




Program 14

Program Statement:
A Python program to create a simple array using numpy.
Python Program:

# Creating single dimensional array using numpy
import numpy
arr = numpy.array([10, 20, 30, 40, 50])  # Create array
print(arr)  # Display array


Output :
C:\>python arr.py
[10 20 30 40 50]


Program 15

Program Statement:
Another version of Program 14 to create an array using import numpy as np.
Python Program:

# Creating single dimensional array using numpy - v2.0
import numpy as np
arr = np.array([10, 20, 30, 40, 50])  # Create array
print(arr)  # Display array

Output :
C:\>python arr.py
[10 20 30 40 50]



Program 16

Program Statement:
Another version of Program 15 to create an array using from numpy import *.
Python Program:

# Creating single dimensional array using numpy - v3.0
from numpy import *
arr = array([10, 20, 30, 40, 50])  # Create array
print(arr)  # Display array

Output :
C:\>python arr.py
[10 20 30 40 50]



Program 17

Program Statement:
A Python program to create a character type array with a group of characters using numpy.
Python Program:

# Creating an array with characters
from numpy import *
arr = array(['a', 'b', 'c', 'd'])  # Create array
print(arr)  # Display array

Result:

C:\>python arr.py
['a' 'b' 'c' 'd']



Program 18

Program Statement:
A Python program to create a string type array using numpy.
Python Program:

# Creating an array with strings
from numpy import *
arr = array(['Delhi', 'Hyderabad', 'Mumbai', 'Ahmedabad'], dtype=str)  # Create array
print(arr)  # Display array

Output :
C:\>python arr.py
['Delhi' 'Hyderabad' 'Mumbai' 'Ahmedabad']


Program 19

Program Statement:
A Python program to create an array from another array using numpy.
Python Program:

# Creating an array from another array
from numpy import *
a = array([1, 2, 3, 4, 5])  # Original array
b = array(a)  # Create b from a using array() function
c = a         # Create c by assigning a to c

# Display the arrays
print("a =", a)
print("b =", b)
print("c =", c)

Output :
C:\>python arr.py
a = [1 2 3 4 5]
b = [1 2 3 4 5]
c = [1 2 3 4 5]



Program 20

Program Statement:
A Python program to create an array with 5 equal points using linspace().
Python Program:
# Creating an array using linspace()
from numpy import *

# Divide 0 to 10 into 5 parts and take those points in the array
a = linspace(0, 10, 5)
print(a)

Output :
C:\>python arr.py
[ 0.   2.5  5.   7.5 10. ]



Program 21

Program Statement:
A Python program to create an array using logspace().
Python Program:

# Creating an array using logspace()
from numpy import *

# Divide the range: 10 power 1 to 10 power 4 into 5 equal parts
# and take those points in the array
a = logspace(1, 4, 5)

# Find no. of elements in a
n = len(a)

# Repeat from 0 to n-1 times
for i in range(n):
    print('%.1f' % a[i], end=' ')  # Display 1 digit after decimal point

Output :
C:\>python arr.py
10.0 56.2 316.2 1778.3 10000.0


Program 22

Program Statement:
A Python program to create an array with even numbers up to 10.
Python Program

# Creating an array with even numbers up to 10
from numpy import *

# Create an array using arange() function
a = arange(2, 11, 2)
print(a)


Output :
C:\>python arr.py
[ 2  4  6  8 10]


Program 23

Program Statement:
A Python program to create arrays using zeros() and ones().
Python Program:
# Creating arrays using zeros() and ones()
from numpy import *

a = zeros(5, int)
print(a)

b = ones(5)  # Default datatype is float
print(b)


Output :
C:\>python arr.py
[0 0 0 0 0]
[1. 1. 1. 1. 1.]



Program 24

Program Statement:
A Python program to perform some mathematical operations on a NumPy array.
Python Program:

# Mathematical operations on arrays
from numpy import *

# Create a numpy array using array() function
arr = array([10, 20, 30.5, -40])
print("Original array:", arr)

# Do arithmetic operations on the elements of the array
print("After adding 5:", arr + 5)
print("After subtracting 5:", arr - 5)
print("After multiplying with 5:", arr * 5)
print("After dividing with 5:", arr / 5)
print("After modulus with 5:", arr % 5)

# We can use the arrays in expressions also
print("Expression value:", (arr + 5) * 2 - 10)

# Do some math functions
print("Sin values:", sin(arr))
print("Cos values:", cos(arr))
print("Tan values:", tan(arr))
print("Biggest element:", max(arr))
print("Smallest element:", min(arr))
print("Sum of all elements:", sum(arr))
print("Average of all elements:", mean(arr))


Output :
C:\>python arr.py
Original array: [ 10.   20.   30.5 -40. ]
After adding 5: [ 15.   25.   35.5 -35. ]
After subtracting 5: [  5.   15.   25.5 -45. ]
After multiplying with 5: [  50.   100.   152.5 -200. ]
After dividing with 5: [ 2.   4.   6.1 -8. ]
After modulus with 5: [0.  0.  0.5 0. ]
Expression value: [ 20.  40.  61. -80.]
Sin values: [-0.54402111  0.91294525 -0.79312724 -0.74511316]
Cos values: [-0.83907153  0.40808206  0.60905598 -0.66693806]
Tan values: [ 0.64836083  2.23716094 -1.30222389  1.11721493]
Biggest element: 30.5
Smallest element: -40.0
Sum of all elements: 20.5
Average of all elements: 5.125



Program 25

Program Statement:
A Python program to compare two arrays and display the resultant Boolean type array.
Python Program:

# To know the result of comparing two arrays
from numpy import *

a = array([1, 2, 3, 0])
b = array([0, 2, 3, 1])

c = a == b
print('Result of a==b:', c)

c = a > b
print('Result of a>b:', c)

c = a <= b
print('Result of a<=b:', c)

Output :
C:\>python arr.py
Result of a==b: [False  True  True False]
Result of a>b: [ True False False False]
Result of a<=b: [False  True  True  True]


Program 26

Program Statement:
A Python program to know the effects of any() and all() functions.
Python Program:

# Using any() and all() functions
from numpy import *

a = array([1, 2, 3, 0])
b = array([0, 2, 3, 1])

c = a > b
print('Result of a>b:', c)

print('Check if any one element is true:', any(c))
print('Check if all elements are true:', all(c))

if any(a > b):
    print('a contains atleast one element greater than those of b')


Output :
C:\>python arr.py
Result of a>b: [ True False False False]
Check if any one element is true: True
Check if all elements are true: False
a contains atleast one element greater than those of b



Program 27

Program Statement:
A Python program to understand the use of logical functions on arrays.
Python Program::
# Using logical_and(), logical_or(), logical_not()
from numpy import *

a = array([1, 2, 3], int)
b = array([0, 2, 3], int)

c = logical_and(a > 0, a < 4)
print(c)

c = logical_or(b >= 0, b == 1)
print(c)

c = logical_not(b)
print(c)

Output :
C:\>python arr.py
[ True  True  True]
[ True  True  True]
[ True False False]



Program 28

Program Statement:
A Python program to compare the corresponding elements of two arrays and retrieve the biggest elements using where().
Python Program:
# Using where() function
from numpy import *

a = array([10, 20, 30, 40, 50], int)
b = array([1, 21, 3, 40, 51], int)

# If a > b then take element from a else from b
c = where(a > b, a, b)
print(c)


Output :
C:\>python arr.py
[10 21 30 40 51]


Program 29

Program Statement:
A Python program to retrieve non-zero elements from an array using the nonzero() function.

Python Program:

# Using nonzero() function
from numpy import *

a = array([1, 2, 0, -1, 0, 6], int)

# Retrieve indexes of non-zero elements from a
c = nonzero(a)

# Display indexes
for i in c:
    print(i)

# Display the elements
print(a[c])

Output :
C:\>python arr.py
[0 1 3 5]
[ 1  2 -1  6]



Program 30

Program Statement:
A Python program to alias an array and understand the effect of aliasing.
Python Program:

# Aliasing an array
from numpy import *

a = arange(1, 6)  # Create a with elements 1 to 5
b = a             # Give another name b to a

print('Original array:', a)
print('Alias array:', b)

b[0] = 99         # Modify 0th element of b
print('After modification:')
print('Original array:', a)
print('Alias array:', b)

Output :
C:\>python arr.py
Original array: [1 2 3 4 5]
Alias array: [1 2 3 4 5]
After modification:
Original array: [99  2  3  4  5]
Alias array: [99  2  3  4  5]



Program 31

Program Statement:
A Python program to create a view of an existing array (shallow copying).
Python Program:

# Creating view for an array
from numpy import *

a = arange(1, 6)  # Create a with elements 1 to 5
b = a.view()      # Create a view of a and call it b

print('Original array:', a)
print('New array:', b)

b[0] = 99         # Modify 0th element of b
print('After modification:')
print('Original array:', a)
print('New array:', b)

Output :

C:\>python arr.py
Original array: [1 2 3 4 5]
New array: [1 2 3 4 5]
After modification:
Original array: [99  2  3  4  5]
New array: [99  2  3  4  5]



Program 32

Program Statement:
A Python program to copy an array as another array (deep copying).
Python Program:

# Copying an array
from numpy import *

a = arange(1, 6)  # Create a with elements 1 to 5
b = a.copy()      # Create a copy of a and call it b

print('Original array:', a)
print('New array:', b)

b[0] = 99         # Modify 0th element of b
print('After modification:')
print('Original array:', a)
print('New array:', b)


Output :
C:\>python arr.py
Original array: [1 2 3 4 5]
New array: [1 2 3 4 5]
After modification:
Original array: [1 2 3 4 5]
New array: [99  2  3  4  5]



Program 33

Program Statement:
A Python program to understand slicing operations on NumPy arrays.
Python Program:


# Slicing an array
from numpy import *

# Create array a with elements 10 to 15
a = arange(10, 16)
print(a)

# Retrieve from 1st to one element prior to 6th element in steps of 2
b = a[1:6:2]
print(b)

# Retrieve all elements from a
b = a[::]
print(b)

# Retrieve from 6-2=4th to one element prior to 2nd element in decreasing step size
b = a[-2:2:-1]
print(b)

# Retrieve from 0th to one element prior to 4th element (6-2=4th)
b = a[:-2:]
print(b)


Output :
C:\>python arr.py
[10 11 12 13 14 15]
[11 13 15]
[10 11 12 13 14 15]
[14 13]
[10 11 12 13]



Program 34

Program Statement:
A Python program to retrieve and display elements of a NumPy array using indexing.
Python Program:

# Indexing an array
from numpy import *

# Create array a with elements 10 to 15
a = arange(10, 16)
print(a)

# Retrieve from 1st to one element prior to 6th element in steps of 2
a = a[1:6:2]
print(a)

# Display elements using indexing
i = 0
while i < len(a):
    print(a[i])
    i += 1

C:\>python arr.py
[10 11 12 13 14 15]
[11 13 15]
11
13
15



Program 36

Program Statement:
A Python program to retrieve the elements from a 3D array using indexing.
Python Program:

# Retrieving the elements from a 3D array using indexing
from numpy import *

# Create a 3D array with size 2x2x3
a = [[[1, 2, 3], [4, 5, 6]],
     [[7, 8, 9], [10, 11, 12]]]

# Display element by element
for i in range(len(a)):
    for j in range(len(a[i])):
        for k in range(len(a[i][j])):
            print(a[i][j][k], end='\t')
        print()
    print()

Output :
C:\>python arr.py
1	2	3	
4	5	6	

7	8	9	
10	11	12	


Program 37 (Labeled "Program 27" due to OCR typo in your text)

Program Statement:
A Python program to accept a matrix from the keyboard and display its transpose matrix.
Python Program:
# Transpose of a matrix
from numpy import *

# Accept number of rows and cols into r, c
r, c = [int(a) for a in input("Enter rows, cols: ").split()]

# Accept matrix elements as a string into str
str = input("Enter matrix elements:\n")

# Convert the string into a matrix with size r x c
x = reshape(matrix(str), (r, c))
print('The original matrix:')
print(x)

print('The transpose matrix:')
y = x.transpose()
print(y)


Output :
C:\>python arr.py
Enter rows, cols: 2 3
Enter matrix elements:
1 2 3 4 5 6
The original matrix:
[[1 2 3]
 [4 5 6]]
The transpose matrix:
[[1 4]
 [2 5]
 [3 6]]



Program 38

Program Statement:
A Python program to accept two matrices from the keyboard and find their product.
Python Program:

# Matrix multiplication
import sys
from numpy import *

# Accept number of rows and cols of first matrix into r1, c1
r1, c1 = [int(a) for a in input("First matrix rows, cols: ").split()]

# Accept number of rows and cols of second matrix into r2, c2
r2, c2 = [int(a) for a in input("Second matrix rows, cols: ").split()]

# Test the condition if c1 != r2, then multiplication is not possible
if c1 != r2:
    print('Multiplication is not possible')
    sys.exit()  # Terminate the program

# Accept first matrix elements as a string into str1
str1 = input('Enter first matrix elements:\n')

# Convert str1 into a matrix with size r1 x c1
x = reshape(matrix(str1), (r1, c1))

# Accept second matrix elements as a string into str2
str2 = input('Enter second matrix elements:\n')

# Convert str2 into a matrix with size r2 x c2
y = reshape(matrix(str2), (r2, c2))

print('The product matrix:')
z = x * y
print(z)

Output :
C:\>python arr.py
First matrix rows, cols: 2 3
Second matrix rows, cols: 3 2
Enter first matrix elements:
1 2 3 4 5 6
Enter second matrix elements:
1 0 0 2 1 -1
The product matrix:
[[ 4  1]
 [10  4]]
