# Chapter 18: Regular Expressions in Python (Programs 1–26)

---

### Program 1: A Python program to create a regular expression to search for strings starting with `m` and having total 3 characters using the `search()` method.

```python
import re

str = 'man sun mop run'
result = re.search(r'm\w\w', str)

if result:  # if result is not None
    print(result.group())
```

**Output:**
```text
C:\>python reg.py
man
```

---

### Program 2: A Python program to create a regular expression to search for strings starting with `m` and having total 3 characters using the `findall()` method.

```python
import re

str = 'man sun mop run'
result = re.findall(r'm\w\w', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
['man', 'mop']
```

---

### Program 3: A Python program to create a regular expression using the `match()` method to search for strings starting with `m` and having total 3 characters.

```python
import re

str = 'man sun mop run'
result = re.match(r'm\w\w', str)
print(result.group())
```

**Output:**
```text
C:\>python reg.py
man
```

---

### Program 4: A Python program to create a regular expression using the `match()` method to search for strings starting with `m` and having total 3 characters.

```python
import re

str = 'sun man mop run'
result = re.match(r'm\w\w', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
None
```

---

### Program 5: A Python program to create a regular expression to split a string into pieces where one or more non-alphanumeric characters are found.

```python
import re

str = 'This; is the: "Core" Python\'s book'
result = re.split(r'\W+', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
['This', 'is', 'the', 'Core', 'Python', 's', 'book']
```

---

### Program 6: A Python program to create a regular expression to replace a string with a new string.

```python
import re

str = 'Kumbhmela will be conducted at Ahmedabad in India.'
res = re.sub(r'Ahmedabad', 'Allahabad', str)
print(res)
```

**Output:**
```text
C:\>python reg.py
Kumbhmela will be conducted at Allahabad in India.
```

---

### Program 7: A Python program to create a regular expression to retrieve all words starting with `a` in a given string.

```python
import re

str = 'an apple a day keeps the doctor away'
result = re.findall(r'a[\w]*', str)

# findall() returns a list; retrieve the elements from list
for word in result:
    print(word)
```

**Output:**
```text
C:\>python reg.py
an
apple
a
ay
away
```

---

### Program 8: A Python program to create a regular expression to retrieve all words starting with a numeric digit.

```python
import re

str = 'The meeting will be conducted on 1st and 21st of every month'
result = re.findall(r'\d[\w]*', str)

for word in result:
    print(word)
```

**Output:**
```text
C:\>python reg.py
1st
21st
```

---

### Program 9: A Python program to create a regular expression to retrieve all words having 5 characters length.

```python
import re

str = 'one two three four five six seven 8 9 10'
result = re.findall(r'\b\w{5}\b', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
['three', 'seven']
```

> **Note:** In Program 9, instead of using the `findall()` method, if we use the `search()` method, it will return the first occurrence of the result only.

---

### Program 10: A Python program to create a regular expression to retrieve the first word having 5 characters length using `search()`.

```python
# search() will give the first matching word only.
import re

str = 'one two three four five six seven 8 9 10'
result = re.search(r'\b\w{5}\b', str)

# Retrieve the word from result object, use group()
print(result.group())
```

**Output:**
```text
C:\>python reg.py
three
```

---

### Program 11: A Python program to create a regular expression to retrieve all the words having at least 4 characters length.

```python
import re

str = 'one two three four five six seven 8 9 10'
result = re.findall(r'\b\w{4,}\b', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
['three', 'four', 'five', 'seven']
```

---

### Program 12: A Python program to create a regular expression to retrieve all words with 3 to 5 characters length.

```python
import re

str = 'one two three four five six seven 8 9 10'
result = re.findall(r'\b\w{3,5}\b', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
['one', 'two', 'three', 'four', 'five', 'six', 'seven']
```

---

### Program 13: A Python program to create a regular expression to retrieve only single digits from a string.

```python
import re

str = 'one two three four five six seven 8 9 10'
result = re.findall(r'\b\d\b', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
['8', '9']
```

---

### Program 14: A Python program to create a regular expression to retrieve the last word of a string, if it starts with `t`.

```python
import re

str = 'one two three one two three'
result = re.findall(r't[\w]*\Z', str)
print(result)
```

**Output:**
```text
C:\>python reg.py
['three']
```

## Chapter 18: Regular Expressions in Python (Programs 15–26)

---

### Program 15: A Python program to create a regular expression to retrieve the phone number of a person.

```python
import re

str = 'Nageswara Rao: 9706612345'
res = re.search(r'\d+', str)
print(res.group())
```

**Output:**
```text
C:\>python reg.py
9706612345
```

---

### Program 16: A Python program to create a regular expression to extract only name and not number from a string.

```python
import re

str = 'Nageswara Rao: 9706612345'
res = re.search(r'\D+', str)
print(res.group())
```

**Output:**
```text
C:\>python reg.py
Nageswara Rao: 
```

---

### Program 17: A Python program to create a regular expression to find all words starting with `an` or `ak`.

```python
import re

str = 'anil akhil anant arun arati arundhati abhijit ankur'
res = re.findall(r'a[nk][\w]*', str)
print(res)
```

**Output:**
```text
C:\>python reg.py
['anil', 'akhil', 'anant', 'ankur']
```

---

### Program 18: A Python program to create a regular expression to retrieve date of births from a string.

```python
import re

str = 'Vijay 20 1-5-2001, Rohit 21 22-10-1990, Sita 22 15-09-2000'
res = re.findall(r'\d{2}-\d{2}-\d{4}', str)
print(res)
```

**Output:**
```text
C:\>python reg.py
['22-10-1990', '15-09-2000']
```

---

### Program 19: A Python program to create a regular expression to check whether a given string is starting with `He` or not.

```python
import re

str = "Hello world"
res = re.search(r"^He", str)

if res:
    print("String starts with 'He'")
else:
    print("String does not start with 'He'")
```

**Output:**
```text
C:\>python reg.py
String starts with 'He'
```

---

### Program 20: A Python program to create a regular expression to search for a word at the ending of a string.

```python
import re

str = "Hello world"
res = re.search(r"world$", str)

if res:
    print("String ends with 'world'")
else:
    print("String does not end with 'world'")
```

**Output:**
```text
C:\>python reg.py
String ends with 'world'
```

---

### Program 21: A Python program to create a regular expression to search at the ending of a string by ignoring the case.

```python
import re

str = "Hello World"
res = re.search(r"world$", str, re.IGNORECASE)

if res:
    print("String ends with 'world'")
else:
    print("String does not end with 'world'")
```

**Output:**
```text
C:\>python reg.py
String ends with 'world'
```

---

### Program 22: A Python program to create a regular expression to retrieve marks and names from a given string.

```python
# Displaying marks and names
import re

str = 'Rahul got 75 marks, Vijay got 55 marks, whereas Subbu got 98 marks.'

# Extract only marks having 2 digits
marks = re.findall(r'\d{2}', str)
print(marks)

# Extract names starting with a capital letter and remaining alphabetic characters
names = re.findall(r'[A-Z][a-z]*', str)
print(names)
```

**Output:**
```text
C:\>python reg.py
['75', '55', '98']
['Rahul', 'Vijay', 'Subbu']
```

---

### Program 23: A Python program to create a regular expression to retrieve the timings either `am` or `pm`.

```python
import re

str = 'The meeting may be at 8am or 9am or 4pm or 5pm'
res = re.findall(r'\dam|\dpm', str)
print(res)
```

**Output:**
```text
C:\>python reg.py
['8am', '9am', '4pm', '5pm']
```

---

### Program 24: A Python program to create a regular expression that reads email-ids from a text file.

```python
import re

# Open the file for reading
f = open('mails.txt', 'r')

# Repeat for each line of the file
for line in f:
    res = re.findall(r'\S+@\S+', line)
    # Display if there are some elements in result
    if len(res) > 0:
        print(res)

# Close the file
f.close()
```

**Output:**
```text
C:\>python reg.py
['nag.r@rediffmail.com', 'Mahesh.k@gmail.com', 'veena@project.org']
```

---

### Program 25: A Python program to retrieve data from a file using regular expressions and then write that data into another file.

```python
import re

# Open the files
f1 = open('salaries.txt', 'r')
f2 = open('newfile.txt', 'w')

# Repeat for each line of the file f1
for line in f1:
    res1 = re.search(r'\d{4}', line)          # Extract id no from f1
    res2 = re.search(r'\d{4,5}\.\d{2}', line) # Extract salary from f1

    # Display them
    print(res1.group(), res2.group())

    # Write id no and salary into f2
    f2.write(res1.group() + "\t")
    f2.write(res2.group() + "\n")

# Close the files
f1.close()
f2.close()
```

**Output:**
```text
C:\>python reg.py
1001 15000.00
1002 9000.50
1003 25575.55
1004 19980.75
```

---

### Program 26: A Python program to retrieve information from an HTML file using a regular expression.

```python
import re
import urllib.request

# Open the html file using urlopen() method
f = urllib.request.urlopen(r'file:///f|/py/breakfast.html')

# Read data from the file object into text string
text = f.read()

# Convert the byte string into normal string
str = text.decode()

# Apply regular expression on the string
result = re.findall(r'<td>\w+</td>\s<td>(\w+)</td>\s<td>(\d\d\.\d\d)</td>', str)

# Display result
print(result)

# Display the items of the result
for item, price in result:
    print("Item= %-15s Price= %-10s" % (item, price))

# Close the file
f.close()
```

**Output:**
```text
C:\>python reg.py
[('Roti', '50.00'), ('Chapatti', '55.75'), ('Dosa', '48.00'), ('Idly', '25.00'), ('Vada', '38.90'), ('Coffee', '20.00'), ('Tea', '15.00')]
Item= Roti            Price= 50.00     
Item= Chapatti        Price= 55.75     
Item= Dosa            Price= 48.00     
Item= Idly            Price= 25.00     
Item= Vada            Price= 38.90     
Item= Coffee          Price= 20.00     
Item= Tea             Price= 15.00     
```
