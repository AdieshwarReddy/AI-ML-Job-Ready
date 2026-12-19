# Python Dictionaries (Programs 1–12)

---

### Program 1: A Python program to create a dictionary with employee details and retrieve the values upon giving the keys.
```python
# Creating dictionary with key-value pairs
dict = {'Name': 'Chandra', 'Id': 200, 'Salary': 9080.50}

# Access value by giving key
print('Name of employee =', dict['Name'])
print('Id number =', dict['Id'])
print('Salary =', dict['Salary'])
```
**Output:**
```text
Name of employee = Chandra
Id number = 200
Salary = 9080.5
```

---

### Program 2: A Python program to retrieve keys, values and key-value pairs from a dictionary.
```python
# Dictionary methods
# Create a dictionary with employee details
dict = {'Name': 'Chandra', 'Id': 200, 'Salary': 9080.50}

print(dict)  # Print entire dictionary

# Display only keys
print('Keys in dict =', dict.keys())

# Display only values
print('Values in dict =', dict.values())

# Display both key and value pairs as tuples
print('Items in dict =', dict.items())
```
**Output:**
```text
{'Name': 'Chandra', 'Id': 200, 'Salary': 9080.5}
Keys in dict = dict_keys(['Name', 'Id', 'Salary'])
Values in dict = dict_values(['Chandra', 200, 9080.5])
Items in dict = dict_items([('Name', 'Chandra'), ('Id', 200), ('Salary', 9080.5)])
```

---

### Program 3: A Python program to create a dictionary and find the sum of values.
```python
# Program to find sum of values in a dictionary
# Enter the dictionary entries from keyboard
dict = eval(input("Enter elements in { }: "))

# Find the sum of values
s = sum(dict.values())
print('Sum of values in the dictionary:', s)  # Display sum
```
**Output:**
```text
Enter elements in { }: {'A': 10, 'B': 20, 'C': 35, 'Anil': 50}
Sum of values in the dictionary: 115
```

---

### Program 4: A Python program to create a dictionary from keyboard and display the elements.
```python
# Creating a dictionary from the keyboard
x = {}  # Take an empty dictionary

print('How many elements? ', end='')
n = int(input())  # n indicates no. of key-value pairs

for i in range(n):  # Repeat for n times
    print('Enter key: ', end='')
    k = input()  # Key is string
    print('Enter its value: ', end='')
    v = int(input())  # Value is integer
    x.update({k: v})  # Store the key-value pair in dictionary x

# Display the dictionary
print('The dictionary is:', x)
```
**Output:**
```text
How many elements? 3
Enter key: Raju
Enter its value: 10
Enter key: Laxmi
Enter its value: 22
Enter key: Salman
Enter its value: 33
The dictionary is: {'Raju': 10, 'Laxmi': 22, 'Salman': 33}
```

---

### Program 5: A Python program to create a dictionary with cricket players names and scores in a match, and retrieve runs by entering the player's name.
```python
# Creating a dictionary with cricket players names and scores
x = {}  # Take empty dictionary

print('How many players? ', end='')
n = int(input())  # n indicates no. of key-value pairs

for i in range(n):  # Repeat for n times
    print('Enter player name: ', end='')
    k = input()  # Key is string
    print('Enter runs: ', end='')
    v = int(input())  # Value is integer
    x.update({k: v})  # Store the key-value pair in dictionary x

# Display only players name
print('\nPlayers in this match:')
for pname in x.keys():  # keys() will give only keys
    print(pname)

# Accept a player name from keyboard
print('Enter player name: ', end='')
name = input()

# Find the runs done by the player
runs = x.get(name, -1)
if runs == -1:
    print('Player not found')
else:
    print('{} made runs {}.'.format(name, runs))
```
**Output:**
```text
How many players? 3
Enter player name: Sachin
Enter runs: 77
Enter player name: Kohli
Enter runs: 40
Enter player name: Sehwag
Enter runs: 89

Players in this match:
Sachin
Kohli
Sehwag
Enter player name: Kohli
Kohli made runs 40.
```

---

### Program 6: A Python program to show the usage of `for` loop to retrieve elements of dictionaries.
```python
# Using for loop with dictionaries
# Take a dictionary
colors = {'r': "Red", 'g': "Green", 'b': "Blue", 'w': "White"}

# Display only keys
for k in colors:
    print(k)

# Pass keys to dictionary and display the values
for k in colors:
    print(colors[k])

# items() method returns key and value pair into k, v
for k, v in colors.items():
    print('Key = {} Value = {}'.format(k, v))
```
**Output:**
```text
r
g
b
w
Red
Green
Blue
White
Key = r Value = Red
Key = g Value = Green
Key = b Value = Blue
Key = w Value = White
```

---

### Program 8: A Python program to sort the elements of a dictionary based on a key or value.
```python
# Sorting a dictionary by key or value
# Take a dictionary
colors = {10: "Red", 35: "Green", 15: "Blue", 25: "White"}

# Sort the dictionary by keys, i.e. 0th element
c1 = sorted(colors.items(), key=lambda t: t[0])
print(c1)

# Sort the dictionary by values, i.e. 1st element
c2 = sorted(colors.items(), key=lambda t: t[1])
print(c2)
```
**Output:**
```text
[(10, 'Red'), (15, 'Blue'), (25, 'White'), (35, 'Green')]
[(15, 'Blue'), (35, 'Green'), (10, 'Red'), (25, 'White')]
```

---

### Program 9: A Python program to convert the elements of two lists into key-value pairs of a dictionary.
```python
# Converting lists into a dictionary
# Take two separate lists with elements
countries = ["USA", "India", "Germany", "France"]
cities = ['Washington', 'New Delhi', 'Berlin', 'Paris']

# Make a dictionary
z = zip(countries, cities)
d = dict(z)

# Display key-value pairs from dictionary d
print('{:15s} -- {:15s}'.format('COUNTRY', 'CAPITAL'))
for k in d:
    print('{:15s} -- {:15s}'.format(k, d[k]))
```
**Output:**
```text
COUNTRY         -- CAPITAL        
USA             -- Washington     
India           -- New Delhi      
Germany         -- Berlin         
France          -- Paris          
```

---

### Program 10: A Python program to convert a string into key-value pairs and store them into a dictionary.
```python
# Converting a string into a dictionary
# Take a string
str = "Vijay=23,Ganesh=20,Lakshmi=19,Nikhil=22"

# Break the string at ',' and then at '='
# Store the pieces into a list lst
lst = []
for x in str.split(','):
    y = x.split('=')
    lst.append(y)

# Convert the list into dictionary 'd'
d = dict(lst)

# Create a new dictionary 'd1' with name as string and age as integer
d1 = {}
for k, v in d.items():
    d1[k] = int(v)

# Display the final dictionary
print(d1)
```
**Output:**
```text
{'Vijay': 23, 'Ganesh': 20, 'Lakshmi': 19, 'Nikhil': 22}
```

---

### Program 11: A Python function to accept a dictionary and display its elements.
```python
# A function that takes a dictionary as parameter
def fun(dictionary):
    for i, j in dictionary.items():
        print(i, '--', j)

# Take a dictionary
d = {'a': 'Apple', 'b': 'Book', 'c': 'Cook'}

# Call the function and pass the dictionary
fun(d)
```
**Output:**
```text
a -- Apple
b -- Book
c -- Cook
```

---

### Program 12: A Python program to create a dictionary that does not change the order of elements.
```python
# Create an ordered dictionary
from collections import OrderedDict

d = OrderedDict()  # d is ordered dictionary
d[10] = 'A'
d[11] = 'B'
d[12] = 'C'
d[13] = 'D'

# Display the ordered dictionary
for i, j in d.items():
    print(i, j)
```
**Output:**
```text
10 A
11 B
12 C
13 D
```
