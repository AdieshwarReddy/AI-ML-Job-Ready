Program 1: A Python program to calculate the area of a circle.

#to find area of a circle

import math #here math module is imported rfloat(input('Enter radius: ')) area math.pir2 #pi is a constant in math module print('Area of circle= area) print('Area of circle= {:0.2f}'.format(area))

Output:

C:\>python area.py

Enter radius: 15.5

Area of circle= 754.7676350249478 Area of circle= 754.77


Program

Program 2: A Python program to express a digit in a word.

understanding if statement

num-1

if num=1:

print("One")

Output:

C:\>python Demo.py

One

Program 3: A Python program to display a group of messages when the condition is

#understanding if statement

str = 'Yes'

if str == 'Yes':

print("Yes")

print("This is what you said")

print("Your response is good")

Output:

C:\>python Demo.py

Yes This is what you said

Your response is good


Program 4: A Python program to test whether a number is even or odd. to know if a given number is even or odd x=10 if x % 20: print(x, is even number")

else:

print(x, " is odd number")

Output:

C:\>python Demo.py 10 is even number

Program 5: A Python program to accept a number from the keyboard and test whether is even or odd.

#to know if a given number is even or odd v2.0 x= int(input("Enter a number: ")) if x % 20: print(x, is even number")

else:

print(x, is odd number")

Output:

C:\>python Demo.py Enter a number: 11 11 is odd number

Program 6: A Python program to test whether a given number is in between 1 and 10,

#using 'and' in if ... else statement x= int(input('Enter a number: '))

if x>=1 and x<=10:

print("You typed", x, "which is between 1 and 10")

else:

print("You typed", x, "which is below 1 or above 10")

Output:

C:\>python Demo.py Enter a number: 9

You typed 9 which is between 1 and 10

Control Statements

123

Program

Program 7: A Python program to know if a given number is zero, positive or negative to know if a given number is zero or ve or ve

num if num

print (hum, "is zero")

elif num>0:

print(num, is positive")

else:

print(num, "is negative")

Output:


C:\>python Demo.py
-5 is negative 

Program 8: A program to accept a numeric digit from keyboard and display in words.

# display a numeric digit in words in wor x =int (input('Enter a digit: '))

if x == 0 : print("ZERO")

elif x ==1 print("ONE") elif x== 2 : print("Two"

elif x ==3 : print("THREE")

elif x ==4 : print("FOUR")

elif x ==5 : print("FIVE")

elif x ==( : print("SIX")

elif x ==7 : print("SEVEN")

elif x ==8 print("EIGHT")

elif x ==9 : print("NINE") #else part not compulsory

Output:

C:\>python Demo.py

Enter a digit: 5

FIVE

Program

Program 9: A Python program to display numbers from 1 to 10 using while loop.

#to display numbers from 1 to 10

x=1

while x<=10:

print(x)

x+=1

print("End")

Output:
C:\>python Demo.py

1
2
3
4
5
6
7
8
9
10
End

Program

Program 10: A Python program to display even numbers between 100 and 200 to display even numbers between 100 and 200

100 while x>=100 and x<=200: print(x) x+-2 

Output:

C:\python Demo.py
 100 
102
 104
.
200


Program 11: A Python program to display even numbers between m and n.

#to display even numbers between mand n

m.n [int(i) for i in input("Enter minimum and maximum range:

").split('.')]

x=m # start from m onwards

if x % 2 1-0 #if x is not even, start from next number

x=x+1

while x>=m and x<=n:

print(x)

x+=2

Output:

C:\>python Demo.py

Enter minimum and maximum range: 11,20

12 
14 
16 
18 
20

Program

Program 12: A Python program to display characters of a string using for loop #to display each character from a string str='Hello

for ch in str: print(ch)

Output

C:\>python Demo.py
 H
e
l
l
o

Program

Program 13: A Python program to display each character from a string using sequenc

index.

#to display each character from a string v2.0

str='Hello

n= len(str) # find no. of chars in str

for i in range(n): print(str[i])


Program 14: A Python program to display odd numbers from 1 to 10 using range

object

to display odd numbers between 1 and 10

for i in range(1, 10, 2):

print(1)

Output

C:\python Demo.py
1
3
5
7
9

Program 15: A program to display numbers from 10 to 1 in descending order.

#to display numbers in descending order
 for x in range (10, 0, 1):

print(x)

10

the
Output:

 C:\>python Demo.py
10
9
8
7
6
5
4
3
2
1


Program

16: A program to display the elements of a list using for loop

Program

take a list of elements Tist [10.20.5. 'A', 'America']

display each element from the list for element in list:

print(element)

Output:

C:\>python Demo.py

10 
20.5
A
America 

Program

Program 17: A Python program to display and find the sum of a list of numbers using for

loop.

#take a list of numbers

# to find sum of list of numbers using for.

list = [10,20,30,40,50]

sum=0 #initially sum is zero

for i in list:

print(i) #display the element from list #add each element to sum

sum+=1

print('Sum= sum)



Output:

C:\>python Demo.py

10

20

30



Program 18: A Python program to display and sum of a list of numbers using while loop.

#to find sum of a list of numbers using while - v2.0

#take a list of numbers

list [10,20,30,40,50]

sum=0 #initially sum is zero 1=0 #take a variable

while i <len (list):

print(list[i])

#display the element from list #add each element to sum

1+=1

sum+=list[1]

print('Sum, sum)

Output:

Same as that of previous program.

40

50



Sum= 150

19.a Python program that displays stars in right angled triangle from using nested loops


# to display stars in right angled triangular form
8for i in range(1, 11):          # to display 10 rows
    for j in range(1, i + 1):   # no. of stars = row number
        print('*', end='')
    print()                     # 


Output :
*
**
***
****
*****
******
*******
********
*********
**********


20.
a Python program that displays stars in right angle triangle from using a single loop
       

rows = 10

for i in range(1, rows + 1):
    print('*' * i)

Out put :
*
**
***
****
*****
******
*******
********
*********
**********



Program 21

Program Statement:
A Python program to display the stars in an equilateral triangular form using a single for loop.

# To display stars in equilateral triangular form
n = 40
for i in range(1, 11):
    print(' ' * n, end='')    # Repeat space for n times
    print('* ' * (i))         # Repeat star for i times
    n -= 1


Output :
                                        * 
                                       * * 
                                      * * * 
                                     * * * * 
                                    * * * * * 
                                   * * * * * * 
                                  * * * * * * * 
                                 * * * * * * * * 
                                * * * * * * * * * 
                               * * * * * * * * * *


Program 22

Program Statement:
A Python program to display numbers from 1 to 100 (multiplication table grid) in 10 rows and 10 columns in a proper format.

# Displaying numbers from 1 to 100 in 10 rows and 10 cols
for x in range(1, 11):
    for y in range(1, 11):
        print('{:8}'.format(x * y), end='')  # Each column size is 8
    print()


Output :

       1       2       3       4       5       6       7       8       9      10
       2       4       6       8      10      12      14      16      18      20
       3       6       9      12      15      18      21      24      27      30
       4       8      12      16      20      24      28      32      36      40
       5      10      15      20      25      30      35      40      45      50
       6      12      18      24      30      36      42      48      54      60
       7      14      21      28      35      42      49      56      63      70
       8      16      24      32      40      48      56      64      72      80
       9      18      27      36      45      54      63      72      81      90
      10      20      30      40      50      60      70      80      90     100


Program Statement:
23.A Python program to search for an element in a list of elements using a for-else loop and break statement.

# Searching for an element in a list
group1 = [1, 2, 3, 4, 5]  # Take a list of elements
search = int(input('Enter element to search: '))

for element in group1:
    if search == element:
        print('Element found in group1')
        break  # Come out of for loop
else:
    print('Element not found in group1')  # This is else suite


Output :
C:\>python Demo.py
Enter element to search: 4
Element found in group1

C:\>python Demo.py
Enter element to search: 6
Element not found in group1


Program 24

Program Statement:
A Python program to display numbers from 10 to 6 and break the loop when the number about to display is 5.

# Using break to come out of while loop
x = 10
while x >= 1:
    print('x =', x)
    x -= 1
    if x == 5:  # If x is 5 then come out from while loop
        break
print("Out of loop")

Output:

C:\>python Demo.py
x = 10
x = 9
x = 8
x = 7
x = 6
Out of loop



Program 25

Program Statement:
A Python program to display numbers from 1 to 5 using the continue statement.

# Using continue to execute next iteration of while loop
x = 0
while x < 10:
    x += 1
    if x > 5:  # If x > 5 then continue next iteration
        continue
    print('x =', x)
print("Out of loop")


Output :
C:\>python Demo.py
x = 1
x = 2
x = 3
x = 4
x = 5
Out of loop



Program 26

Program Statement:
A program to know that pass does nothing.

# Using pass to do nothing
x = 0
while x < 10:
    x += 1
    if x > 5:  # If x > 5 then do nothing
        pass
    print('x =', x)
print("Out of loop")


Output:
C:\>python Demo.py
x = 1
x = 2
x = 3
x = 4
x = 5
x = 6
x = 7
x = 8
x = 9
x = 10
Out of loop



Program 27

Program Statement:
A Python program to retrieve only negative numbers from a list of numbers using pass.


# Retrieving only negative numbers from a list
num = [1, 2, 3, -4, -5, -6, -7, 8, 9]

for i in num:
    if i > 0:
        pass  # We are not interested
    else:
        print(i)  # This is what we need

Output :

C:\>python Demo.py
-4
-5
-6
-7


Program 28

Program Statement:
A program to assert that the user enters a number greater than zero.
# Understanding assert statement
x = int(input('Enter a number greater than 0: '))
assert x > 0, "Wrong input entered"
print('U entered:', x)


Output :
C:\>python Demo.py
Enter a number greater than 0: 5
U entered: 5

C:\>python Demo.py
Enter a number greater than 0: -2
Traceback (most recent call last):
  File "Demo.py", line 3, in <module>
    assert x > 0, "Wrong input entered"
AssertionError: Wrong input entered


Program 29

Program Statement:
A Python program to handle the AssertionError exception that is given by the assert statement.

# To handle AssertionError raised by assert
x = int(input('Enter a number greater than 0: '))
try:
    assert (x > 0)  # Exception may occur here
    print('U entered:', x)
except AssertionError:
    print("Wrong input entered")  # This is executed in case of exception

Output:
C:\>python Demo.py
Enter a number greater than 0: -5
Wrong input entered


Program 30

Program Statement:
A function to find the sum of two numbers.
Python Program:
python
# Function to find sum of two numbers
def sum(a, b):
    print('Sum =', a + b)

# Call sum() and pass 10 and 15
sum(10, 15)
sum(1.5, 2.5)  # Call sum() and pass 1.5

Output :

C:\>python Demo.py
Sum = 25
Sum = 4.0


Program 31

Program Statement:
A Python program to write a function that returns the result of the sum of two numbers.
Python Program:
python
# Function to return sum of two numbers
def sum(a, b):
    return a + b  # Result is returned from here

# Call sum() and pass 5 and 10
res = sum(5, 10)  # Get the returned result into res
print('The result is', res)

Output :
C:\>python Demo.py
The result is 15



Program 33

Program Statement:
Write a Python program to generate the Fibonacci number series.
Python Program:
python
# Program to display Fibonacci series
n = int(input('How many Fibonaccis? '))
f1 = 0  # This is first Fibonacci no
f2 = 1  # This is the second one
c = 2   # Counts the no of Fibonaccis

if n == 1:
    print(f1)
elif n == 2:
    print(f1, '\n', f2, sep='')
else:
    print(f1, '\n', f2, sep='')
    while c < n:
        f = f1 + f2  # Add two Fibonaccis to get the new one
        print(f)
        f1, f2 = f2, f  # This is same as f1=f2, f2=f
        c += 1  # Increment counter

Output :
C:\>python fibo.py
How many Fibonaccis? 10
0
1
1
2
3
5
8
13
21
34




Program Statement:
Write a Python program to calculate the Sine value of a given angle in degrees by evaluating the Sine series.


# Program to evaluate Sine series
# Accept user input
x, n = [int(i) for i in input("Enter angle value, no. of iterations: ").split(',')]

# Convert the angle from degrees into radians
r = (x * 3.14159) / 180

# This becomes the first term
t = r

# Till now, find the sum
sum = r

# Display the iteration number and sum
print('Iteration= %d\tSum= %f' % (1, sum))

# Denominator for the second term
i = 2

# Repeat for 2nd to nth terms
for j in range(2, n + 1):
    t = (-1) * t * r * r / (i * (i + 1))  # Find the next term
    sum = sum + t                          # Add it to sum
    print('Iteration= %d\tSum= %f' % (j, sum))
    i += 2  # Increase i value by 2 for denominator for next term



Output:
C:\>python sine.py
Enter angle value, no. of iterations: 60, 10
Iteration= 1	Sum= 1.047197
Iteration= 2	Sum= 0.855800
Iteration= 3	Sum= 0.866295
Iteration= 4	Sum= 0.866021
Iteration= 5	Sum= 0.866025
Iteration= 6	Sum= 0.866025
Iteration= 7	Sum= 0.866025
Iteration= 8	Sum= 0.866025
Iteration= 9	Sum= 0.866025
Iteration= 10	Sum= 0.866025


Program Statement:
Write a Python program to find the Cosine value of a given angle in degrees by evaluating the Cosine series.


# Program to evaluate Cosine series
# Accept user input
x, n = [int(i) for i in input("Enter angle value, no. of iterations: ").split(',')]

# Convert the angle from degrees into radians
r = (x * 3.14159) / 180

# This becomes the first term
t = 1

# Till now, sum is 1 only
sum = 1

# Display the iteration number and sum
print('Iteration= %d\tSum= %f' % (1, sum))

# Denominator for the second term
i = 1

# Repeat for 2nd to nth terms
for j in range(2, n + 1):
    t = (-1) * t * r * r / (i * (i + 1))  # Find the next term
    sum = sum + t                          # Add it to sum
    print('Iteration= %d\tSum= %f' % (j, sum))
    i += 2  # Increase i value by 2 for denominator for next term


Output :
C:\>python cos.py
Enter angle value, no. of iterations: 60, 10
Iteration= 1	Sum= 1.000000
Iteration= 2	Sum= 0.451690
Iteration= 3	Sum= 0.501797
Iteration= 4	Sum= 0.499965
Iteration= 5	Sum= 0.500001
Iteration= 6	Sum= 0.500001
Iteration= 7	Sum= 0.500001
Iteration= 8	Sum= 0.500001
Iteration= 9	Sum= 0.500001
Iteration= 10	Sum= 0.500001



Program 36

Program Statement:
Write a Python program to evaluate the exponential series (\(e^{x}\)).


C:\>python eval.py
Enter power of e, no. of iterations: 2, 15
Iteration= 1	Sum= 1.000000
Iteration= 2	Sum= 3.000000
Iteration= 3	Sum= 5.000000
Iteration= 4	Sum= 6.333333
Iteration= 5	Sum= 7.000000
Iteration= 6	Sum= 7.266667
Iteration= 7	Sum= 7.355556
Iteration= 8	Sum= 7.380952
Iteration= 9	Sum= 7.387302
Iteration= 10	Sum= 7.388713
Iteration= 11	Sum= 7.388995
Iteration= 12	Sum= 7.389046
Iteration= 13	Sum= 7.389055
Iteration= 14	Sum= 7.389056
Iteration= 15	Sum= 7.389056
