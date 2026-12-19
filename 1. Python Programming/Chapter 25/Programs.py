# Chapter 25: Data Science Using Python (Data Visualization with Matplotlib)

---

### Prerequisites & Setup
Before running these programs, ensure `matplotlib` and `pandas` are installed in your Python environment:
```text
C:\>pip install matplotlib pandas
```

---

### Program 1: A Python program to display employee ID numbers on the X-axis and salaries on the Y-axis as a bar graph.

* **Save File As:** `bar_emp.py`
* **How to Run:** Run `python bar_emp.py` in your terminal. A Matplotlib GUI window will pop up displaying the red bar chart.

```python
# Bar graph with employee IDs and salaries
import matplotlib.pyplot as plt
import pandas as pd

# Take employee data as a dictionary
empdata = {
    "empid":,
    "ename": ["Ganesh Rao", "Anil Kumar", "Gaurav Gupta", "Hema Chandra", "Laxmi Prasanna", "Anant Nag"],
    "sal": [10000, 23000.50, 18000.33, 16500.50, 12000.75, 9999.99],
    "doj": ["10-10-2000", "3-20-2002", "3-3-2002", "9-10-2000", "10-8-2000", "9-9-1999"]
}

# Create a DataFrame
df = pd.DataFrame(empdata)

# Extract empid and salary data into x and y variables
x = df['empid']
y = df['sal']

# Create bar graph
plt.bar(x, y, label='Employee data', color='red')

# Set x and y axis labels
plt.xlabel('Employee ids')
plt.ylabel('Employee salaries')

# Set company title
plt.title('MICROSOFT INC')

# Show legend
plt.legend()

# Display the graph
plt.show()
```

**Output (`Matplotlib Window`):**
```text
C:\>python bar_emp.py

+-------------------------------------------------------------------+

| [Figure 1] MICROSOFT INC                              [_] [□] [X] |
+-------------------------------------------------------------------+

| 25000 |                                   [■ Employee data]       |
|       |        ██                                                 |
| 20000 |        ██                                                 |
|       |        ██     ██                                          |
| 15000 |        ██     ██     ██                                   |
|       |        ██     ██     ██     ██                            |
| 10000 | ██     ██     ██     ██     ██     ██                     |
|  5000 | ██     ██     ██     ██     ██     ██                     |
|     0 +--------------------------------------------------------   |
|        1001   1002   1003   1004   1005   1006                    |
|                         Employee ids                              |
+-------------------------------------------------------------------+
```

---

### Program 2: A program to display employee ID numbers on the X-axis and salaries on the Y-axis as a grouped bar graph for two departments.

* **Save File As:** `bars.py`
* **How to Run:** Run `python bars.py` in your terminal to compare **Sales** (red) and **Production** (green) department salaries.

```python
# Bar graph with IDs and salaries for two departments
import matplotlib.pyplot as plt

# Take employee IDs and salaries for Sales dept
x = [1001, 1003, 1006, 1007, 1009, 1011]
y = [10000, 23000.50, 18000.33, 16500.50, 12000.75, 9999.99]

# Take employee IDs and salaries for Production dept
x1 = [1002, 1004, 1010, 1008, 1014, 1015]
y1 = [5000, 6000, 4500.00, 12000, 9000, 10000]

# Create bar graphs
plt.bar(x, y, label='Sales dept', color='red')
plt.bar(x1, y1, label='Production dept', color='green')

# Set the labels and legend
plt.xlabel('emp id')
plt.ylabel('salaries')
plt.title('MICROSOFT INC')
plt.legend()

# Display the bar graph
plt.show()
```

**Output (`Matplotlib Window`):**
```text
C:\>python bars.py

+-------------------------------------------------------------------+

| [Figure 1] MICROSOFT INC                              [_] [□] [X] |
+-------------------------------------------------------------------+

| 25000 |                                [■ Sales dept (Red)]       |
|       |    ██                          [■ Production dept (Green)]|
| 20000 |    ██                                                     |
|       |    ██   ██  ██                                            |
| 15000 |    ██   ██  ██                                            |
|       | ██ ██   ██  ██ ▓▓ ██          ▓▓  ▓▓                      |
|  5000 | ██ ██ ▓▓██ ▓▓██ ▓▓ ██ ▓▓       ▓▓  ▓▓                     |
|     0 +--------------------------------------------------------   |
|       1001 1003 1006 1007 1009 1011  1014 1015                    |
|                            emp id                                 |
+-------------------------------------------------------------------+
```

---

### Program 3: A program to display a histogram showing the number of employees in specific age groups.

* **Save File As:** `histo.py`
* **How to Run:** Run `python histo.py` in your terminal to group individual ages into 10-year intervals (`bins`).

```python
# Histogram of employee ages
import matplotlib.pyplot as plt

# Individual ages and bins of ages
emp_ages = [22, 45, 30, 59, 58, 56, 57, 45, 43, 43, 50, 40, 34, 33, 25, 19]
bins = [0, 10, 20, 30, 40, 50, 60]

# Create histogram of bar type
plt.hist(emp_ages, bins, histtype='bar', rwidth=0.8, color='cyan', label='Age distribution')

# Set labels
plt.xlabel('employee ages')
plt.ylabel('no. of employees')
plt.title('ORACLE CORP')
plt.legend()

# Draw the histogram
plt.show()
```

**Output (`Matplotlib Window`):**
```text
C:\>python histo.py

+-------------------------------------------------------------------+

| [Figure 1] ORACLE CORP                                [_] [□] [X] |
+-------------------------------------------------------------------+

| 5 |                                      ████                     |
| 4 |                             ████     ████                     |
| 3 |                    ████     ████     ████                     |
| 2 |           ████     ████     ████     ████                     |
| 1 |  ████     ████     ████     ████     ████                     |
| 0 +------------------------------------------------------------   |
|   0       10       20       30       40       50       60         |
|                        employee ages                              |
+-------------------------------------------------------------------+
```

---

### Program 4: A program to display a pie chart showing the percentage of employees in each department of a company.

* **Save File As:** `pie.py`
* **How to Run:** Run `python pie.py` in your terminal to view the exploded department breakdown.

```python
# To display employees of different depts in pie chart
import matplotlib.pyplot as plt

# Take the percentages of employees of 4 departments
slices = [50, 20, 15, 15]

# Take the department names
depts = ['Sales', 'Production', 'HR', 'Finance']

# Take the colors for each department
cols = ['magenta', 'cyan', 'brown', 'gold']

# Create a pie chart
plt.pie(slices, labels=depts, colors=cols, startangle=90,
        explode=(0, 0.2, 0, 0), shadow=True, autopct='%.1f%%')

# Set title and legend
plt.title('WIPRO')
plt.legend()

# Show the pie chart
plt.show()
```

**Output (`Matplotlib Window`):**
```text
C:\>python pie.py

+-------------------------------------------------------------------+

| [Figure 1] WIPRO                                      [_] [□] [X] |
+-------------------------------------------------------------------+

|  [Legend: ■ Sales | ■ Production | ■ HR | ■ Finance]              |
|                                                                   |
|                         . - ~ ~ ~ - .                             |
|                     . '      |        ' .                         |
|                   /          |           \                        |
|                  |   Sales   |   Finance  |                       |
|                  |   50.0%   |    15.0%   |                       |
|                  |           +----------- |                       |
|                   \         /  HR 15.0%  /                        |
|                     ' .   /   . - ~ - . '                         |
|                         '   / Prod 20% \ (Exploded Slice)         |
|                             ' - . _ . - '                         |
+-------------------------------------------------------------------+
```

---

### Program 5: A program to create a line graph to show the profits of a company across various years.

* **Save File As:** `line.py`
* **How to Run:** Run `python line.py` in your terminal to inspect annual profit trends.

```python
# To display profits of a company year-wise
import matplotlib.pyplot as plt

years = ['2012', '2013', '2014', '2015', '2016', '2017']
profits = [9, 10, 10.5, 8.8, 10.9, 9.75]

# Create the line graph
plt.plot(years, profits, 'blue')

# Set title and labels
plt.title('XYZ COMPANY')
plt.xlabel('Years')
plt.ylabel('Profits in Million Rs')

# Show the line chart
plt.show()
```

**Output (`Matplotlib Window`):**
```text
C:\>python line.py

+-------------------------------------------------------------------+

| [Figure 1] XYZ COMPANY                                [_] [□] [X] |
+-------------------------------------------------------------------+

| 11.0 |                                          * (10.9)          |
| 10.5 |                     * (10.5)            / \                |
| 10.0 |          * (10.0)  / \                 /   \               |
|  9.5 |         /         /   \               /     * (9.75)       |
|  9.0 |  * (9) /               \             /                     |
|  8.5 |                         * (8.8) ----'                      |
|      +---------------------------------------------------------   |
|       2012      2013      2014      2015      2016      2017      |
|                              Years                                |
+-------------------------------------------------------------------+
```

---

## Matplotlib Quick Reference Cheat Sheet

| Chart Type | Function | Key Parameters | Best Used For |
| :--- | :--- | :--- | :--- |
| **Bar Chart** | `plt.bar(x, y)` | `color`, `width`, `label` | Comparing discrete categories or IDs |
| **Histogram** | `plt.hist(data, bins)` | `histtype`, `rwidth`, `color` | Showing frequency distribution across ranges |
| **Pie Chart** | `plt.pie(slices)` | `labels`, `colors`, `explode`, `autopct`, `shadow`, `startangle` | Displaying percentage parts of a whole |
| **Line Graph** | `plt.plot(x, y)` | `color`, `linestyle`, `marker`, `linewidth` | Tracking continuous trends over time |
| **Scatter Plot** | `plt.scatter(x, y)` | `color`, `marker`, `s` (size), `alpha` | Finding correlations between two numeric variables |

### Common Customization Functions
* `plt.xlabel('text')` / `plt.ylabel('text')` — Adds axis labels.
* `plt.title('text')` — Sets the chart title.
* `plt.legend()` — Displays the legend box using the `label` values passed to plot functions.
* `plt.grid(True)` — Adds background grid lines for easier reading.
* `plt.savefig('chart.png')` — Saves the figure as an image file before calling `plt.show()`.
*
