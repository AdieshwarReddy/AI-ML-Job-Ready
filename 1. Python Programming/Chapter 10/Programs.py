# Python Lists & Tuples (Programs 1–19)

---

### Program 1: A Python program to create lists with different types of elements.
```python
# A general way to create lists
# Create a list with integer numbers
num = [10, 20, 30, 40, 50]
print('Total list =', num)  # Display total list
print('First = %d, Last = %d' % (num[0], num[4]))  # Display first and last elements

# Create a list with strings
names = ["Raju", "Vani", "Gopal", "Laxmi"]
print('Total list =', names)  # Display entire list
print('First = %s, Last = %s' % (names[0], names[3]))  # Display first and last elements

# Create a list with different elements
x = [10, 20, 10.5, 2.55, "Ganesh", 'Vishnu']
print('Total list =', x)  # Display entire list
print('First = %d, Last = %s' % (x[0], x[5]))  # Display first and last elements
```
**Output:**
```text
Total list = [10, 20, 30, 40, 50]
First = 10, Last = 50
Total list = ['Raju', 'Vani', 'Gopal', 'Laxmi']
First = Raju, Last = Laxmi
Total list = [10, 20, 10.5, 2.55, 'Ganesh', 'Vishnu']
First = 10, Last = Vishnu
```

---

### Program 2: A Python program to create lists using `range()` function.
```python
# Creating lists using range() function
# Create a list with 0 to 9 consecutive integer numbers
list1 = range(10)
for i in list1:  # Display element by element
    print(i, end=' ')
print()  # Throw cursor to next line

# Create list with integers from 5 to 9
list2 = range(5, 10)
for i in list2:
    print(i, end=' ')
print()

# Create a list with odd numbers from 5 to 9
list3 = range(5, 10, 2)  # Step size is 2
for i in list3:
    print(i, end=' ')
```
**Output:**
```text
0 1 2 3 4 5 6 7 8 9 
5 6 7 8 9 
5 7 9 
```

---

### Program 3: A Python program to access list elements using loops.
```python
# Displaying list elements using while and for loops
list = [10, 20, 30, 40, 50]

print('Using while loop')
i = 0
while i < len(list):  # Repeat from 0 to length of list
    print(list[i])
    i = i + 1

print('Using for loop')
for i in list:  # Repeat for all elements
    print(i)
```
**Output:**
```text
Using while loop
10
20
30
40
50
Using for loop
10
20
30
40
50
```

---

### Program 4: A Python program to display the elements of a list in reverse order.
```python
# Displaying list elements in reverse order
days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday']

print('\nIn reverse order: ')
i = len(days) - 1  # i will be 4
while i >= 0:
    print(days[i])  # Display from 4th to 0th elements
    i -= 1

print('\nIn reverse order: ')
i = -1  # days[-1] represents last element
while i >= -len(days):  # Display from -1st to -5th elements
    print(days[i])
    i -= 1
```
**Output:**
```text
In reverse order: 
Thursday
Wednesday
Tuesday
Monday
Sunday

In reverse order: 
Thursday
Wednesday
Tuesday
Monday
Sunday
```

---

### Program 5: A Python program to understand list processing methods.
```python
# Python's list methods
num = [10, 20, 30, 40, 50]

n = len(num)
print('No. of elements in num:', n)

num.append(60)
print('num after appending 60:', num)

num.insert(0, 5)
print('num after inserting 5 at 0th position:', num)

num1 = num.copy()
print('Newly created list num1:', num1)

num.extend(num1)
print('num after appending num1:', num)

n = num.count(50)
print('No. of times 50 found in the list num:', n)

num.remove(50)
print('num after removing 50:', num)

num.pop()
print('num after removing ending element:', num)

num.sort()
print('num after sorting:', num)

num.reverse()
print('num after reversing:', num)

num.clear()
print('num after removing all elements:', num)
```
**Output:**
```text
No. of elements in num: 5
num after appending 60: [10, 20, 30, 40, 50, 60]
num after inserting 5 at 0th position: [5, 10, 20, 30, 40, 50, 60]
Newly created list num1: [5, 10, 20, 30, 40, 50, 60]
num after appending num1: [5, 10, 20, 30, 40, 50, 60, 5, 10, 20, 30, 40, 50, 60]
No. of times 50 found in the list num: 2
num after removing 50: [5, 10, 20, 30, 40, 60, 5, 10, 20, 30, 40, 50, 60]
num after removing ending element: [5, 10, 20, 30, 40, 60, 5, 10, 20, 30, 40, 50]
num after sorting: [5, 5, 10, 10, 20, 20, 30, 30, 40, 40, 50, 60]
num after reversing: [60, 50, 40, 40, 30, 30, 20, 20, 10, 10, 5, 5]
num after removing all elements: []
```

---

### Program 6: A Python program to find maximum and minimum elements in a list of elements.
```python
# Finding biggest and smallest numbers in a list of numbers
x = []  # Take an empty list

print('How many elements? ', end='')
n = int(input())  # Accept input into n

for i in range(n):  # Repeat for n times
    print('Enter element: ', end='')
    x.append(int(input()))  # Add the element to the list x

print('The list is:', x)  # Display the list

big = x[0]    # Initially 0th element becomes maximum and minimum
small = x[0]

for i in range(1, n):  # Repeat from 1 to n-1 elements
    if x[i] > big:
        big = x[i]     # If any other element is big, take it as big
    if x[i] < small:
        small = x[i]   # If any other element is small, take it as small

print('Maximum is:', big)    # Display max and min elements
print('Minimum is:', small)
```
**Output:**
```text
How many elements? 5
Enter element: 20
Enter element: 10
Enter element: 5
Enter element: 20
Enter element: 15
The list is: [20, 10, 5, 20, 15]
Maximum is: 20
Minimum is: 5
```

---

### Program 7: A Python program to sort the list elements using bubble sort technique.
```python
# Sorting a list using bubble sort technique
x = []  # Create an empty list to store integers

# Store elements into the list x
print('How many elements? ', end='')
n = int(input())  # Accept input into n

for i in range(n):  # Repeat for n times
    print('Enter element: ', end='')
    x.append(int(input()))  # Add the element to the list x

print('Original list:', x)

# Bubble sort
flag = False  # When swapping is done, flag becomes True
for i in range(n - 1):  # i is from 0 to n-1
    for j in range(n - 1 - i):  # j is from 0 to one element lesser than i
        if x[j] > x[j + 1]:  # If 1st element is bigger than the 2nd one
            t = x[j]  # Swap j and j+1 elements
            x[j] = x[j + 1]
            x[j + 1] = t
            flag = True  # Swapping done, hence flag is True
    if flag == False:  # No swapping means list is in sorted order
        break  # Come out of inner for loop
    else:
        flag = False  # Assign initial value to flag

print('Sorted list:', x)
```
**Output:**
```text
How many elements? 5
Enter element: 1
Enter element: 5
Enter element: 4
Enter element: 3
Enter element: 2
Original list: [1, 5, 4, 3, 2]
Sorted list: [1, 2, 3, 4, 5]
```

---

### Program 8: A Python program to know how many times an element occurred in the list.
```python
# Counting how many times an element occurred in the list
x = []  # Take an empty list

n = int(input('How many elements? '))  # Accept input into n

for i in range(n):  # Repeat for n times
    print('Enter element: ', end='')
    x.append(int(input()))  # Add the element to the list x

print('The list is:', x)  # Display the list

y = int(input('Enter element to count: '))
c = 0
for i in x:
    if y == i:
        c += 1

print('{} is found {} times.'.format(y, c))
```
**Output:**
```text
How many elements? 5
Enter element: 40
Enter element: 20
Enter element: 30
Enter element: 40
Enter element: 50
The list is: [40, 20, 30, 40, 50]
Enter element to count: 40
40 is found 2 times.
```

---

### Program 9: A Python program to find common elements in two lists.
```python
# Finding common elements in two lists
# Take two lists
scholar1 = ['Vinay', 'Krishna', 'Saraswathi', 'Govind']
scholar2 = ['Rosy', 'Govind', 'Tanushri', 'Vinay', 'Vishal']

# Convert them into sets
s1 = set(scholar1)
s2 = set(scholar2)

# Find intersection of two sets
s3 = s1.intersection(s2)

# Convert the resultant set into a list
common = list(s3)

# Display the list
print(common)
```
**Output:**
```text
['Vinay', 'Govind']
```

---

### Program 10: A Python program to create a list with employee data and then retrieve particular employee details.
```python
# Retrieving employee details from a list
emp = []  # Take an empty list

n = int(input('How many employees? '))  # Accept input into n

for i in range(n):  # Repeat for n times
    print('Enter id: ', end='')
    emp.append(int(input()))
    print('Enter name: ', end='')
    emp.append(input())
    print('Enter salary: ', end='')
    emp.append(float(input()))

print('The list is created with employee data.')

id = int(input('Enter employee id: '))

# Display employee details upon taking id
for i in range(len(emp)):
    if id == emp[i]:
        print('Id = {:d}, Name = {:s}, Salary = {:.2f}'.format(emp[i], emp[i + 1], emp[i + 2]))
        break
```
**Output:**
```text
How many employees? 4
Enter id: 10
Enter name: Vijaya lakshmi
Enter salary: 9000.50
Enter id: 11
Enter name: Gourishankar
Enter salary: 9500.50
Enter id: 12
Enter name: Anil kumar
Enter salary: 8000
Enter id: 13
Enter name: Hema chandra
Enter salary: 8500.75
The list is created with employee data.
Enter employee id: 12



Program 19: A program to delete an element from a particular position in the tuple.

```python

Deleting an element of a tuple

num = (10, 20, 30, 40, 50)
print(num)

Accept position number of the element to delete

pos = int(input('Enter position no: '))

Copy from 0th to pos-2 into another tuple num1

num1 = num[0:pos - 1]

Concatenate the remaining elements of num from pos till end

num = num1 + num[pos:]
print(num)
 **Output:** text
(10, 20, 30, 40, 50)
Enter position no: 3
(10, 20, 40, 50)
```
