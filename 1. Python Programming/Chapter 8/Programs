Program 1

Program Statement:
A Python program to access each element of a string in forward and reverse orders using a while loop.
Python Program:

# Indexing on strings
s = 'Core Python'

# Access each character using while loop
n = len(s)  # n = no. of chars in s
i = 0       # i = 0, 1, 2... n-1
while i < n:
    print(s[i], end=' ')
    i += 1

print()  # Put cursor into next line

# Access in reverse order
i = -1      # i = -1, -2, -3... -n
while i >= -n:
    print(s[i], end=' ')
    i -= 1

print()  # Put cursor into next line

# Access in reverse order using negative index
i = 1       # i = 1, 2, 3... n
n = len(s)  # n = no. of chars in s
while i <= n:
    print(s[-i], end=' ')
    i += 1


C:\>python str.py
C o r e   P y t h o n 
n o h t y P   e r o C 
n o h t y P   e r o C 



Program 2

Program Statement:
A Python program to access the characters of a string using a for loop (both forward and reverse order).

# Accessing elements of a string using for loop
s = 'Core Python'

# Access each letter using for loop
for i in s:
    print(i, end=' ')

print()  # Put cursor into next line

# Access in reverse order
for i in s[::-1]:
    print(i, end=' ')

Output :
C:\>python str.py
C o r e   P y t h o n 
n o h t y P   e r o C 



Program 3

Program Statement:
A Python program to know whether a substring exists in a main string or not.

# Python code 
# To know whether substring is in main string or not
s = input('Enter main string: ')
sub = input('Enter sub string: ')

if sub in s:
    print(sub + ' is found in main string')
else:
    print(sub + ' is not found in the main string')

Output :
C:\>python str.py
Enter main string: This is Core Python
Enter sub string: Core
Core is found in main string


Program 4

Program Statement:
A Python program to find the first occurrence of a substring in a given main string using find().
Python Program:

# To find first occurrence of substring in a main string
s = input('Enter main string: ')
sub = input('Enter sub string: ')

# Find position of sub in s (search from 0th to last character)
n = s.find(sub, 0, len(s))

# find() returns -1 if substring is not found
if n == -1:
    print('Sub string not found')
else:
    print('Sub string found at position:', n + 1)


Output :
C:\>python str.py
Enter main string: This is a book
Enter sub string: is
Sub string found at position: 3



Program 5

Program Statement:
A Python program to find the first occurrence of a substring in a given string using the index() method.




Program :
# To find first occurrence of substring in a main string
s = input('Enter main string: ')
sub = input('Enter sub string: ')

# Find position of sub in s (search from 0th to last character)
try:
    n = s.index(sub, 0, len(s))
except ValueError:
    print('Sub string not found')
else:
    print('Sub string found at position:', n + 1)

Output :
C:\>python str.py
Enter main string: This is a book
Enter sub string: is
Sub string found at position: 3



Program 6

Program Statement:
A Python program to display all positions of a substring in a given main string.
Python Program:

# To find all occurrences of substring in a main string
s = input('Enter main string: ')
sub = input('Enter sub string: ')

i = 0
flag = False  # Becomes True if substring is found
n = len(s)

while i < n:  # Repeat from 0th to nth characters
    pos = s.find(sub, i, n)
    if pos != -1:  # If found, display its position
        print('Found at position:', pos + 1)
        i = pos + 1  # Search from pos+1 position onwards
        flag = True
    else:
        i = i + 1  # Search from next character onwards

if flag == False:
    print('Sub string not found')


Output :
C:\>python str.py
Enter main string: This is a book
Enter sub string: is
Found at position: 3
Found at position: 6


Program 7

Program Statement:
A Python program to display all positions of a substring in a given main string (Version 2.0).
Python Program:

# To find all occurrences of substring in a main string - v2.0
s = input('Enter main string: ')
sub = input('Enter sub string: ')

flag = False
pos = -1
n = len(s)

while True:  # Repeat forever
    pos = s.find(sub, pos + 1, n)
    if pos == -1:
        break
    print('Found at position:', pos + 1)
    flag = True

if flag == False:
    print('Not found')

Output :
C:\>python str.py
Enter main string: This is a book
Enter sub string: is
Found at position: 3
Found at position: 6



Program 8

Program Statement:
A Python program to accept and display a group of numbers separated by spaces.
Python Program:

# To accept a group of numbers and display them
s = input('Enter numbers separated by space: ')

# Cut the string where a space is found
lst = s.split(' ')

# Display the numbers from the list
for i in lst:
    print(i)

Output :
C:\>python str.py
Enter numbers separated by space: 10 20 30 40
10
20
30
40



Program 9

Program Statement:
A Python program to know the type of character entered by the user.
Python Program:


# To know the nature of a character
s = input('Enter a character: ')
ch = s[0]  # Take only the 0th character into ch

# Test ch
if ch.isalnum():
    print('It is alphabet or numeric character')
    if ch.isalpha():
        print('It is an alphabet')
        if ch.isupper():
            print('It is capital letter')
        else:
            print('It is lowercase letter')
    else:
        print('It is a numeric digit')
elif ch.isspace():
    print('It is a space')
else:
    print('It may be a special character')

Output :
C:\>python str.py
Enter a character: a
It is alphabet or numeric character
It is an alphabet
It is lowercase letter

C:\>python str.py
Enter a character: &
It may be a special character



Program 10

Program Statement:
A Python program to sort a group of strings into alphabetical order.
Python Program:

# Sorting a group of strings
str_list = []  # Take an empty list

# Accept how many strings
n = int(input('How many strings? '))

# Append strings to str_list
for i in range(n):
    print('Enter string: ', end='')
    str_list.append(input())

# Sort the list
str1 = sorted(str_list)

# Display the sorted list
print('Sorted list:')
for i in str1:
    print(i)

Output :
C:\>python str.py
How many strings? 5
Enter string: Hyderabad
Enter string: Delhi
Enter string: Ahmedabad
Enter string: Kolkata
Enter string: Chennai
Sorted list:
Ahmedabad
Chennai
Delhi
Hyderabad
Kolkata



Program 11

Program Statement:
A Python program to search for the position of a string in a given group of strings.
Python Program:
# Searching for a string in a group of strings
str_list = []  # Take an empty list

# Accept how many strings
n = int(input('How many strings? '))

# Append strings to str_list
for i in range(n):
    print('Enter string: ', end='')
    str_list.append(input())

# Ask for the string to search
s = input('Enter string to search: ')

# Linear search or sequential search
flag = False
for i in range(len(str_list)):
    if s == str_list[i]:
        print('Found at:', i + 1)
        flag = True

if flag == False:
    print('Not found')

Output
C:\>python str.py
How many strings? 5
Enter string: Ramesh
Enter string: Kumar
Enter string: Sriya
Enter string: Vinod
Enter string: Ramesh
Enter string to search: Ramesh
Found at: 1
Found at: 5



Program 12

Program Statement:
A Python program to find the length of a string without using the len() function.
Python Program:

# To find number of characters in a string
s = input('Enter a string: ')

i = 0
for ch in s:
    print(s[i], end='')
    i += 1

print('\nNo. of characters:', i)

Output :
C:\>python str.py
Enter a string: This is a book
This is a book
No. of characters: 14



Program 13

Program Statement:
A Python program to find the number of words in a string.
Python Program:
# To find number of words in a string
s = input('Enter string: ')

i = c = 0
flag = True  # Becomes False when no space is found

for ch in s:
    # Count only when there is no space previously
    if flag == False and s[i] == ' ':
        c += 1
    # If a space is found, take flag as True
    if s[i] == ' ':
        flag = True
    else:
        flag = False
    i += 1

print('No. of words:', c + 1)

C:\>python str.py
Enter string: R Nageswara Rao
No. of words: 3



Program 14

Program Statement:
A Python program to insert a substring into a string at a particular position.
Python Program:
# To insert a substring in a string
s = input('Enter a string: ')
sub = input('Enter a sub string: ')
n = int(input('Enter position no: '))

# Decrease n by 1 to insert in correct 0-based index
n -= 1

# Find the number of characters in s, sub
l1 = len(s)
l2 = len(sub)

# Take another string as a list
str1 = []

# Append 0 to n-1 characters from s to str1
for i in range(n):
    str1.append(s[i])

# Append substring to str1
for i in range(l2):
    str1.append(sub[i])

# Append the remaining characters from s to str1
for i in range(n, l1):
    str1.append(s[i])

# Convert individual characters of list into a string using join()
str1 = ''.join(str1)

# Display the total string
print(str1)

Output :
C:\>python str.py
Enter a string: It is summer
Enter a sub string: hot
Enter position no: 7
It is hotsummer
