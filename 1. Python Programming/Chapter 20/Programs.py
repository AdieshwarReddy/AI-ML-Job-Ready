# Chapter 20: Date and Time in Python (Programs 1–12)

---

### Program 1: A Python program to measure the time in seconds since the epoch.

```python
# Knowing the time since the epoch
import time

epoch = time.time()  # Call time() function of time module
print(epoch)
```

**Output:**
```text
C:\>python ep.py
1462077746.917558
```

---

### Program 2: A Python program to get date and time from the epoch time.

```python
import time

# Converting the epoch time into date and time
# localtime() converts the epoch time into time_struct object t
t = time.localtime(1462077746.917558)

# Retrieve the date from the structure t
d = t.tm_mday
m = t.tm_mon
y = t.tm_year
print('Current date is: %d - %d - %d' % (d, m, y))

# Retrieve the time from the structure t
h = t.tm_hour
m = t.tm_min
s = t.tm_sec
print('Current time is: %d : %d : %d' % (h, m, s))
```

**Output:**
```text
C:\>python ep.py
Current date is: 1 - 5 - 2016
Current time is: 10 : 12 : 26
```

---

### Program 3: A Python program to convert epoch time into corresponding date and time.

```python
# Convert epoch time into date and time using ctime()
import time

t = time.ctime(1462077746.917558)  # ctime() with epoch seconds
print(t)
```

**Output:**
```text
C:\>python ep2.py
Sun May  1 10:12:26 2016
```

---

### Program 4: A Python program to know the current date and time using `ctime()` function.

```python
# Finding current date and time using ctime()
import time

t = time.ctime()  # ctime() without epoch time
print(t)
```

**Output:**
```text
C:\>python ep3.py
Sun May  1 11:05:33 2016
```

---

### Program 5: A Python program to know the local date and time.

```python
# Finding current date and time
from datetime import *

now = datetime.now()
print(now)
print('Date now: {}/{}/{}'.format(now.day, now.month, now.year))
print('Time now: {}:{}:{}'.format(now.hour, now.minute, now.second))
```

**Output:**
```text
C:\>python date.py
2016-05-01 11:12:34.706623
Date now: 1/5/2016
Time now: 11:12:34
```

---

### Program 6: A Python program to know today's date and time.

```python
# Finding today's date and time
from datetime import *

# today() of datetime class gives date and time
tdm = datetime.today()
print("Today's date and time:", tdm)

# today() of date class gives the date only
td = date.today()
print("Today's date:", td)
```

**Output:**
```text
C:\>python dates.py
Today's date and time: 2016-05-01 11:33:14.725549
Today's date: 2016-05-01
```

---

### Program 7: A Python program to create a `datetime` object by combining `date` and `time` objects.

```python
# Combining date and time
from datetime import *

d = date(2016, 4, 29)
t = time(15, 30)
dt = datetime.combine(d, t)
print(dt)
```

**Output:**
```text
C:\>python dates.py
2016-04-29 15:30:00
```

---

### Program 8: A Python program to create a `datetime` object and then change its contents.

```python
# Creating datetime object and change its contents
from datetime import *

# Create a datetime object
dt1 = datetime(year=2016, month=6, day=24, hour=15, minute=30, second=15)
print(dt1)

# Change its year, month and hour values
dt2 = dt1.replace(year=2017, hour=20, month=10)
print(dt2)
```

**Output:**
```text
C:\>python dates.py
2016-06-24 15:30:15
2017-10-24 20:30:15
```

---

### Program 9: A Python program to convert a date into a required string format.

```python
# Formatting the date
from datetime import *

# Get current date into td object
td = date.today()
print(td)

# Format the td and convert into string str
str = td.strftime("%d, %B, %Y")
print(str)
```

**Output:**
```text
C:\>python dates.py
2016-05-01
01, May, 2016
```

---

### Program 10: A Python program to find the day of the year and the weekday name.

```python
# Finding the day of the year
from datetime import *

# Get today's date
td = date.today()
# Display content of td object
print(td)

# %j returns day of the year as: 001, 002, ... 366
s1 = td.strftime("%j")
print('Today is', s1, 'th day of the current year')

# Find the weekday name
s2 = td.strftime("%A")
print('It is', s2)
```

**Output:**
```text
C:\>python dates.py
2016-05-01
Today is 122 th day of the current year
It is Sunday
```

---

### Program 11: A Python program to format the time using `strftime()` method.

```python
# Formatting the current time
from datetime import *

# Create datetime object with current date and time
dt = datetime.now()
# Display content of dt object
print(dt)

# Display only time
print('Current time:', dt.strftime("%H:%M:%S"))
```

**Output:**
```text
C:\>python dates.py
2016-05-01 14:55:18.118699
Current time: 14:55:18
```

---

### Program 12: A Python program to accept a date from the keyboard and display the day of the week.

```python
# Finding day of the week
from datetime import *

# Accept date, month and year from the keyboard
d, m, y = [int(x) for x in input("Enter a date: ").split('/')]

# Store them in date class object 'dt'
dt = date(y, m, d)

# %w gives day number (0=Sunday..6=Saturday) and %A full name of weekday
print(dt.strftime('Day %w of the week. This is %A'))
```

**Output:**
```text
C:\>python dates.py
Enter a date: 29/6/1966
Day 3 of the week. This is Wednesday
```
## Chapter 20: Date and Time in Python (Programs 13–23)

---

### Program 13: A Python program to find the difference in number of days, weeks and months between two given dates.

```python
# Difference in days, weeks and months between two dates
from datetime import *

# Enter the two dates from the keyboard
d1, m1, y1 = [int(x) for x in input("Enter first date: ").split('/')]
d2, m2, y2 = [int(x) for x in input("Enter second date: ").split('/')]

# Create date class objects with the input
dt1 = date(y1, m1, d1)
dt2 = date(y2, m2, d2)

# Find days difference between these two dates
dt = dt1 - dt2
print('Days difference =', dt)

# Find difference in weeks
weeks, days = divmod(dt.days, 7)
print('Weeks difference =', weeks)

# Find difference in months
months, days = divmod(dt.days, 30)
print('Months difference =', months)
```

**Output:**
```text
C:\>python diff.py
Enter first date: 12/2/1970
Enter second date: 11/3/1965
Days difference = 1799 days, 0:00:00
Weeks difference = 257
Months difference = 59
```

---

### Program 14: A Python program to find difference between two dates along with times.

```python
# Difference between two dates along with times
from datetime import *

# Create two datetime objects that store date and time
d1 = datetime(2000, 6, 25, 8, 00, 25)
d2 = datetime(2016, 5, 20, 7, 55, 15)

# Find the difference in days and time
diff = d2 - d1
print(diff)

# Divide days by 7 to get weeks and remaining days
weeks, days = divmod(diff.days, 7)

# Divide seconds by 3600 to get hours and remaining seconds
hrs, secs = divmod(diff.seconds, 3600)

# Divide remaining seconds by 60 to get minutes
mins = secs // 60

# Take remaining seconds from the remainder of division
secs = secs % 60

print('Difference is %d weeks, %d days, %d hours, %d minutes and %d seconds' % (weeks, days, hrs, mins, secs))
```

**Output:**
```text
C:\>python diff.py
5807 days, 23:54:50
Difference is 829 weeks, 4 days, 23 hours, 54 minutes and 50 seconds
```

---

### Program 15: A Python program to find future date and time from an existing date and time.

```python
# Finding future date and time
from datetime import *

# Store the date and time in datetime object: d1
d1 = datetime(2016, 4, 29, 16, 45, 0)

# Define the duration using timedelta object: period1
period1 = timedelta(days=10, seconds=10, minutes=20, hours=12)

# Add the duration to d1 and display
print('The new date and time is:', d1 + period1)
```

**Output:**
```text
C:\>python dates.py
The new date and time is: 2016-05-10 05:05:10
```

---

### Program 16: A Python program to display the next 10 dates continuously.

```python
# Displaying a range of continuous dates
from datetime import *

# Start with today
d = date.today()
print(d)

# Or any other date
# d = date(1966, 6, 29)

# Add 1 to 9 days and get future dates
for x in range(1, 10):
    nextdate = d + timedelta(days=x)
    print(nextdate)
```

**Output:**
```text
C:\>python dates.py
2016-04-30
2016-05-01
2016-05-02
2016-05-03
2016-05-04
2016-05-05
2016-05-06
2016-05-07
2016-05-08
2016-05-09
```

---

### Program 17: A Python program to accept date of births of two persons and determine the older person.

```python
# To know who is older
from datetime import *

# Enter birth dates and store into date class objects
d1, m1, y1 = [int(x) for x in input("Enter first person's birth date (DD/MM/YYYY): ").split('/')]
b1 = date(y1, m1, d1)

d2, m2, y2 = [int(x) for x in input("Enter second person's birth date (DD/MM/YYYY): ").split('/')]
b2 = date(y2, m2, d2)

# Compare the birth dates
if b1 == b2:
    print('Both persons are of equal age')
elif b1 > b2:
    print('The second person is older')
else:
    print('The first person is older')
```

**Output:**
```text
C:\>python dates.py
Enter first person's birth date (DD/MM/YYYY): 10/1/1990
Enter second person's birth date (DD/MM/YYYY): 10/2/1989
The second person is older
```

---

### Program 18: A Python program to sort a group of given dates in ascending order.

```python
# Sorting dates
from datetime import *

# Take an empty list
group = []

# Add today's date to list, i.e., 2016-04-30
group.append(date.today())

# Create some more dates and add them to list
d = date(2015, 6, 29)
group.append(d)

d = date(2014, 6, 30)
group.append(d)

# Add 25 days to the date and add to list
group.append(d + timedelta(days=25))

# Sort the list
group.sort()

# Display sorted dates
for d in group:
    print(d)
```

**Output:**
```text
C:\>python dates.py
2014-06-30
2014-07-25
2015-06-29
2016-04-30
```

---

### Program 19: A Python program to generate random numbers in a range with some time delay between each number.

```python
# To generate random numbers between 100 and 200 every 3.5 secs
import time, random

# Generate 10 random numbers
for i in range(10):
    # Generate in the range 100 to 200
    num = random.randrange(100, 200, 5)
    print(num)
    # Suspend execution for 3.5 seconds
    time.sleep(3.5)
```

**Output:**
```text
C:\>python rand.py
195
160
140
125
180
110
155
190
135
170
```

---

### Program 20: A Python program to find the execution time of a program.

```python
# To measure the time taken by the program
from time import *

# Note the starting time of the program
t1 = perf_counter()

# Do some processing
i, sum = 0, 0
while i < 1000000:
    sum += i
    i += 1

# Make the processor or PVM sleep for 3 seconds
# This is also measured by the perf_counter()
sleep(3)

# Note the ending time of the program
t2 = perf_counter()

# Find time for the program in seconds
print('Execution time = %f seconds' % (t2 - t1))
```

**Output:**
```text
C:\>python time.py
Execution time = 3.289487 seconds
```

---

### Program 21: A Python program to enter a year number and display whether it is leap year or not.

```python
# To test whether leap year or not
from calendar import *

y = int(input('Enter year: '))
if isleap(y):
    print(y, 'is leap year')
else:
    print(y, 'is not leap')
```

**Output:**
```text
C:\>python leap.py
Enter year: 2016
2016 is leap year
```

---

### Program 22: A Python program to display the calendar for a given month and year.

```python
# To display calendar of given month of the year
from calendar import *

# Ask for month and year
yy = int(input('Enter year: '))
mm = int(input('Enter month: '))

# Display the calendar for that month
str = month(yy, mm)
print(str)
```

**Output:**
```text
F:\py>python cal.py
Enter year: 2016
Enter month: 5
      May 2016
Mo Tu We Th Fr Sa Su
                   1
 2  3  4  5  6  7  8
 9 10 11 12 13 14 15
16 17 18 19 20 21 22
23 24 25 26 27 28 29
30 31
```

---

### Program 23: A Python program to display the calendar for all months of a given year.

```python
# To display calendar for entire year
from calendar import *

year = int(input('Enter year: '))
print(calendar(year, 2, 1, 8, 3))
```

**Output:**
```text
F:\py>python cal.py
Enter year: 2016
                                  2016

      January                   February                   March
Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su
             1  2  3       1  2  3  4  5  6  7          1  2  3  4  5  6
 4  5  6  7  8  9 10       8  9 10 11 12 13 14       7  8  9 10 11 12 13
11 12 13 14 15 16 17      15 16 17 18 19 20 21      14 15 16 17 18 19 20
18 19 20 21 22 23 24      22 23 24 25 26 27 28      21 22 23 24 25 26 27
25 26 27 28 29 30 31      29                        28 29 30 31

       April                      May                       June
Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su
             1  2  3                         1             1  2  3  4  5
 4  5  6  7  8  9 10       2  3  4  5  6  7  8       6  7  8  9 10 11 12
11 12 13 14 15 16 17       9 10 11 12 13 14 15      13 14 15 16 17 18 19
18 19 20 21 22 23 24      16 17 18 19 20 21 22      20 21 22 23 24 25 26
25 26 27 28 29 30         23 24 25 26 27 28 29      27 28 29 30
                          30 31

        July                     August                  September
Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su
             1  2  3       1  2  3  4  5  6  7                1  2  3  4
 4  5  6  7  8  9 10       8  9 10 11 12 13 14       5  6  7  8  9 10 11
11 12 13 14 15 16 17      15 16 17 18 19 20 21      12 13 14 15 16 17 18
18 19 20 21 22 23 24      22 23 24 25 26 27 28      19 20 21 22 23 24 25
25 26 27 28 29 30 31      29 30 31                  26 27 28 29 30

      October                   November                  December
Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su      Mo Tu We Th Fr Sa Su
                1  2          1  2  3  4  5  6                1  2  3  4
 3  4  5  6  7  8  9       7  8  9 10 11 12 13       5  6  7  8  9 10 11
10 11 12 13 14 15 16      14 15 16 17 18 19 20      12 13 14 15 16 17 18
17 18 19 20 21 22 23      21 22 23 24 25 26 27      19 20 21 22 23 24 25
24 25 26 27 28 29 30      28 29 30                  26 27 28 29 30 31
31
```
