# Chapter 17: Files in Python (Programs 1–16)

---

### Program 1: A Python program to create a text file to store individual characters.

```python
# Creating a file to store characters
f = open('myfile.txt', 'w')

# Enter characters from keyboard
str = input('Enter text: ')

# Write the string into file
f.write(str)

# Close the file
f.close()
```

**Output:**
```text
C:\>python create.py
Enter text: This is my first line.
```

---

### Program 2: A Python program to read characters from a text file.

```python
# Reading characters from file
f = open('myfile.txt', 'r')

# Read all characters from file
str = f.read()

# Display them on the screen
print(str)

# Closing the file
f.close()
```

**Output:**
```text
C:\>python read.py
This is my first line.
```

---

### Program 3: A Python program to store a group of strings into a text file.

```python
# Creating a file with strings
f = open('myfile.txt', 'w')

# Enter strings from keyboard
print('Enter text (@ at end): ')
str = ''
while str != '@':
    str = input()
    if str != '@':
        f.write(str + "\n")

# Closing the file
f.close()
```

**Output:**
```text
C:\>python create1.py
Enter text (@ at end): 
This is my file line one.
This is line two.
@
```

---

### Program 5: A Python program to append data to an existing file and then display the entire file.

```python
# Appending and then reading strings
f = open('myfile.txt', 'a+')

print('Enter text to append (@ at end): ')
str = ''
while str != '@':
    str = input()
    if str != '@':
        f.write(str + "\n")

# Put the file pointer to the beginning of file
f.seek(0, 0)

# Read strings from the file
print('The file contents are: ')
str = f.read()
print(str)

# Closing the file
f.close()
```

**Output:**
```text
C:\>python append.py
Enter text to append (@ at end): 
This line is added.
@
The file contents are: 
This is my file line one.
This is line two.
This line is added.
```

---

### Program 6: A Python program to know whether a file exists or not.

```python
# Checking if file exists and then reading data
import os, sys

fname = input('Enter filename: ')

if os.path.isfile(fname):
    f = open(fname, 'r')
else:
    print(fname + ' does not exist')
    sys.exit()

# Read strings from the file
print('The file contents are: ')
str = f.read()
print(str)

# Closing the file
f.close()
```

**Output:**
```text
C:\>python check.py
Enter filename: myfile.txt
The file contents are: 
This is my file line one.
This is line two.
This line is added.

C:\>python check.py
Enter filename: yourfile.txt
yourfile.txt does not exist
```

---

### Program 7: A Python program to count number of lines, words and characters in a text file.

```python
# Counting number of lines, words and characters in a file
import os, sys

fname = input('Enter filename: ')

if os.path.isfile(fname):
    f = open(fname, 'r')
else:
    print(fname + ' does not exist')
    sys.exit()

# Initialize the counters to 0
cl = cw = cc = 0

# Read line by line from the file
for line in f:
    words = line.split()
    cl += 1
    cw += len(words)
    cc += len(line)

print('No. of lines:', cl)
print('No. of words:', cw)
print('No. of characters:', cc)

# Close the file
f.close()
```

**Output:**
```text
C:\>python count.py
Enter filename: myfile.txt
No. of lines: 3
No. of words: 13
No. of characters: 61
```

---

### Program 8: A Python program to copy an image file into another file.

```python
# Copying an image into a file
f1 = open('cat.jpg', 'rb')
f2 = open('new.jpg', 'wb')

# Read bytes from f1 and write into f2
bytes = f1.read()
f2.write(bytes)

# Close the files
f1.close()
f2.close()
```

**Output:**
```text
C:\>python copy.py
C:\>
```

---

### Program 9: A Python program to use 'with' to open a file and write some strings into the file.

```python
# With statement to open a file
with open('sample.txt', 'w') as f:
    f.write('I am a learner\n')
    f.write('Python is attractive\n')
```

**Output:**
```text
C:\>python with1.py
```

---

### Program 10: A Python program to use 'with' to open a file and read data from it.

```python
# Using with statement to open a file
with open('sample.txt', 'r') as f:
    for line in f:
        print(line)
```

**Output:**
```text
C:\>python with2.py
I am a learner

Python is attractive
```

---

### Program 11: A Python program to create an Emp class with employee details as instance variables.

```python
# Emp class - Save this as Emp.py
class Emp:
    def __init__(self, id, name, sal):
        self.id = id
        self.name = name
        self.sal = sal

    def display(self):
        print("{:5d} {:20s} {:10.2f}".format(self.id, self.name, self.sal))
```

**Output:**
```text
C:\>python Emp.py
C:\>
```

---

### Program 12: A Python program to pickle Emp class objects.

```python
# Pickle - store Emp class objects into emp.dat file
import Emp, pickle

# Open emp.dat file as a binary file for writing
f = open('emp.dat', 'wb')
n = int(input('How many employees? '))

for i in range(n):
    id = int(input('Enter id: '))
    name = input('Enter name: ')
    sal = float(input('Enter salary: '))

    # Create Emp class object
    e = Emp.Emp(id, name, sal)

    # Store the object e into the file f
    pickle.dump(e, f)

# Close the file
f.close()
```

**Output:**
```text
C:\>python pick.py
How many employees? 3
Enter id: 100
Enter name: Sai Kumar
Enter salary: 9000.00
Enter id: 101
Enter name: Ravi Teja
Enter salary: 8900.50
Enter id: 102
Enter name: Harsh Deep
Enter salary: 12000.75
```

---

### Program 13: A Python program to unpickle Emp class objects.

```python
# Unpickle or object de-serialization
import Emp, pickle

# Open the file to read objects
f = open('emp.dat', 'rb')

print('Employees details: ')
while True:
    try:
        # Read object from file f
        obj = pickle.load(f)
        # Display the contents of employee obj
        obj.display()
    except EOFError:
        print('End of file reached...')
        break

# Close the file
f.close()
```

**Output:**
```text
C:\>python unpick.py
Employees details: 
  100 Sai Kumar               9000.00
  101 Ravi Teja               8900.50
  102 Harsh Deep             12000.75
End of file reached...
```

---

### Program 14: A Python program to create a binary file and store a few records.

```python
# Create cities.bin file with cities names
# Take the record size as 20 bytes
reclen = 20

# Open the file in wb mode as binary file
with open("cities.bin", "wb") as f:
    n = int(input('How many entries? '))
    for i in range(n):
        city = input('Enter city name: ')
        ln = len(city)
        # Increase the city name to 20 chars by adding remaining spaces
        city = city + (reclen - ln) * " "
        # Convert city name into byte string
        city = city.encode()
        # Write the city name into the file
        f.write(city)
```

**Output:**
```text
C:\>python create.py
How many entries? 4
Enter city name: Delhi
Enter city name: Hyderabad
Enter city name: Pune
Enter city name: Ahmedabad
```

---

### Program 15: A Python program to randomly access a record from a binary file.

```python
# Reading city name based on record number
reclen = 20

# Open the file in binary mode for reading
with open('cities.bin', 'rb') as f:
    n = int(input('Enter record number: '))
    # Move file pointer to the end of n-1 th record
    f.seek(reclen * (n - 1))
    # Get the n th record with 20 chars
    str = f.read(reclen)
    # Convert the byte string into ordinary string
    print(str.decode())
```

**Output:**
```text
C:\>python read.py
Enter record number: 2
Hyderabad
```

---

### Program 16: A Python program to search for city name in the file and display the record number that contains the city name.

```python
# Searching the city name in the file
import os

reclen = 20

# Find size of the file
size = os.path.getsize('cities.bin')
print('Size of file = {} bytes'.format(size))

# Find number of records in the file
n = int(size / reclen)
print('No. of records = {}'.format(n))

# Open the file in binary mode for reading
with open('cities.bin', 'rb') as f:
    name = input('Enter city name: ')
    # Convert name into binary string
    name = name.encode()
    # Position represents the position of file pointer
    position = 0
    found = False

    for i in range(n):
        f.seek(position)
        str = f.read(20)
        if name in str:
            print('Found at record no:', (i + 1))
            found = True
        position += reclen

    if not found:
        print('City not found')
```

**Output:**
```text
C:\>python read1.py
Use code with caution.
Size of file = 80 bytes
No. of records = 4
Enter city name: Hyderabad
Found at record no: 2
```

## Chapter 17: Files in Python (Programs 17–31)

---

### Program 17: A Python program to update or modify a record in a binary file.

```python
# Updating the city name in the file
import os

# Take record length as 20 characters
reclen = 20

# Find size of the file
size = os.path.getsize('cities.bin')
print('Size of file = {} bytes'.format(size))

# Find number of records in the file
n = int(size / reclen)
print('No. of records = {}'.format(n))

# Open the file in binary mode for reading and writing
with open('cities.bin', 'r+b') as f:
    name = input('Enter city name: ')
    # Convert name into binary string
    name = name.encode()

    newname = input('Enter new name: ')
    # Find length of newname
    ln = len(newname)
    # Add spaces to make its length to be 20
    newname = newname + (20 - ln) * " "
    # Convert newname into binary string
    newname = newname.encode()

    # Position represents the position of file pointer
    position = 0
    # found becomes True if city is found in the file
    found = False

    # Repeat for n records in the file
    for i in range(n):
        # Place the file pointer at position
        f.seek(position)
        # Read 20 characters
        str = f.read(20)
        # If found
        if name in str:
            print('Updated record no:', (i + 1))
            found = True
            # Go back 20 bytes from current position
            f.seek(-20, 1)
            # Update the record
            f.write(newname)
        # Go to the next record
        position += reclen

    if not found:
        print('City not found')
```

**Output:**
```text
C:\>python update.py
Size of file = 80 bytes
No. of records = 4
Enter city name: Hyderabad
Enter new name: Bangalore
Updated record no: 2
```

---

### Program 18: A Python program to delete a specific record from the binary file.

```python
# Deleting a record from the file
import os

# Take record length as 20 characters
reclen = 20

# Find size of the file
size = os.path.getsize('cities.bin')

# Find number of records in the file
n = int(size / reclen)

# Open the cities.bin for reading
f1 = open('cities.bin', 'rb')
# Open file2.bin for writing
f2 = open('file2.bin', 'wb')

# Accept city name from keyboard
city = input("Enter city name to delete: ")

# Add spaces so that it will have 20 characters length
ln = len(city)
city = city + (reclen - ln) * " "

# Convert city name to binary string
city = city.encode()

# Repeat for all the n records
for i in range(n):
    # Read one record from f1 file
    str = f1.read(reclen)
    # If it is not the city name, store into f2 file
    if str != city:
        f2.write(str)

print("Record deleted...")

# Close the files
f1.close()
f2.close()

# Delete the cities.bin file
os.remove("cities.bin")

# Rename file2.bin as cities.bin
os.rename("file2.bin", "cities.bin")
```

**Output:**
```text
C:\>python del.py
Enter city name to delete: Bangalore
Record deleted...
```

---

### Program 19: A Python program to create a phone book with names and phone numbers.

```python
# Create phonebook.dat file
with open("phonebook.dat", "wb") as f:
    # Write data into the file
    n = int(input('How many entries? '))
    for i in range(n):
        name = input('Enter name: ')
        phone = input('Enter phone no: ')
        # Convert name and phone from strings to bytes
        name = name.encode()
        phone = phone.encode()
        # Write the data into the file
        f.write(name + phone)
```

**Output:**
```text
C:\>python demo.py
How many entries? 3
Enter name: Viswajith
Enter phone no: 9880125566
Enter name: Manoj
Enter phone no: 7700177001
Enter name: Dheerendra
Enter phone no: 8989189891
```

---

### Program 20: A Python program to use mmap and perform various operations on a binary file.

```python
# Using mmap on a binary file
import mmap, sys

# Display a menu
print('1 to display all the entries')
print('2 to display phone number')
print('3 to modify an entry')
print('4 exit')

ch = input('Your choice: ')
if ch == '4':
    sys.exit()

with open("phonebook.dat", "r+b") as f:
    # Memory-map the file, size 0 means whole file
    mm = mmap.mmap(f.fileno(), 0)

    # Display the entire file
    if ch == '1':
        print(mm.read().decode())

    # Display phone number
    if ch == '2':
        name = input('Enter name: ')
        # Find position of name
        n = mm.find(name.encode())
        # Go to end of name
        n1 = n + len(name)
        # Display the next 10 bytes
        ph = mm[n1 : n1 + 10]
        print('Phone no:', ph.decode())

    # Modify phone number
    if ch == '3':
        name = input('Enter name: ')
        # Find position of name
        n = mm.find(name.encode())
        # Go to end of name
        n1 = n + len(name)
        # Enter new phone number
        ph1 = input('Enter new phone number: ')
        # The old phone number is 10 bytes after n1
        mm[n1 : n1 + 10] = ph1.encode()

    # Close the map
    mm.close()
```

**Output:**
```text
C:\>python demo1.py
1 to display all the entries
2 to display phone number
3 to modify an entry
4 exit
Your choice: 2
Enter name: Manoj
Phone no: 7700177001

C:\>python demo1.py
1 to display all the entries
2 to display phone number
3 to modify an entry
4 exit
Your choice: 3
Enter name: Dheerendra
Enter new phone number: 9999911111
```

---

### Program 21: A Python program to compress the contents of files.

```python
# Zipping the contents of files
from zipfile import *

# Create zip file
f = ZipFile('test.zip', 'w', ZIP_DEFLATED)

# Add some files; these are zipped
f.write('file1.txt')
f.write('file2.txt')
f.write('file3.txt')

# Close the zip file
print('test.zip file created...')
f.close()
```

**Output:**
```text
C:\>python compress.py
test.zip file created...
```

---

### Program 22: A Python program to unzip the contents of the files that are available in a zip file.

```python
# To view/extract contents of zipped files
from zipfile import *

# Open the zip file
z = ZipFile('test.zip', 'r')

# Extract all the files which are in the zip file
z.extractall()
```

**Output:**
```text
C:\>python uncompress.py
```

---

### Program 23: A Python program to know the current working directory.

```python
import os

# Get current working directory
current = os.getcwd()
print('Current directory =', current)
```

**Output:**
```text
F:\py>python os.py
Current directory = F:\py
```

---

### Program 24: A Python program to create a subdirectory and then a sub-subdirectory in the current directory.

```python
import os

# Create a subdirectory by the name mysub
os.mkdir('mysub')

# Create a sub-subdirectory by the name mysub2
os.mkdir('mysub/mysub2')
```

**Output:**
```text
F:\py>python os.py
```

---

### Program 25: A Python program to use the makedirs() function to create sub and sub-subdirectories.

```python
import os

# Create sub and sub-subdirectories
os.makedirs('newsub/newsub2')
```

**Output:**
```text
F:\py>python os.py
```

---

### Program 26: A Python program to change to another directory.

```python
import os

# Change to newsub2 directory
os.chdir('newsub/newsub2')

# Get current working directory
current = os.getcwd()
print('Current directory =', current)
```

**Output:**
```text
F:\py>python os.py
Current directory = F:\py\newsub\newsub2
```

---

### Program 27: A Python program to remove a subdirectory that is inside another directory.

```python
import os

# To remove newsub2 directory
os.rmdir('newsub/newsub2')
```

**Output:**
```text
F:\py>python os.py
```

---

### Program 28: A Python program to remove a group of directories in the path.

```python
import os

# To remove mysub3, mysub2 and then mysub
os.removedirs('mysub/mysub2/mysub3')
```

**Output:**
```text
F:\py>python os.py
```

---

### Program 29: A Python program to rename a directory.

```python
import os

# To rename enum as newenum
os.rename('enum', 'newenum')
```

**Output:**
```text
F:\py>python os.py
```

---

### Program 30: A Python program to display all contents of the current directory.

```python
import os

for dirpath, dirnames, filenames in os.walk("."):
    print('Current path:', dirpath)
    print('Directories:', dirnames)
    print('Files:', filenames)
    print()
```

**Output:**
```text
F:\py>python os.py
Current path: .
Directories: ['mysub']
Files: ['demo.py', 'demo1.py', 'emp.dat', 'Emp.py', 'files.py', 'new.jpg', 'os.py', 'os1.txt', 'output.txt', 'phonebook.dat', 'random.py', 'test.py', 'update.py']

Current path: .\mysub
Directories: ['mysub1']
Files: []

Current path: .\mysub\mysub1
Directories: []
Files: ['myf.txt']
```


Program 31: A Python program to display Python program files available in the current directory.

```python
import os

Execute dir command of DOS operating system

os.system('dir *.py')
```
Output:
```text
F:\py>python os.py
Volume in drive F is New Volume
Volume Serial Number is 8683-5092
Directory of F:\py
04/09/2016  09:09 PM               483 demo.py
04/09/2016  09:52 PM             1,203 demo1.py
04/08/2016  11:20 PM               260 Emp.py
04/14/2016  09:31 PM               482 files.py
04/14/2016  11:27 PM                85 os.py
04/10/2016  07:17 PM               475 random.py
04/10/2016  08:26 PM               556 test.py
04/10/2016  09:02 PM             1,513 update.py
8 File(s)          4,664 bytes
0 Dir(s)  136,625,213,440 bytes free
```
