# Chapter 24: Python's Database Connectivity (Part 1: Concepts, MySQL Setup & Programs 1–11)

---

## 1. Advantages of a DBMS over Flat Files

Storing application data in plain text or binary files works for tiny scripts, but fails at scale. A **Database Management System (DBMS)** solves these limitations:

| Feature | Flat File System (`.txt`, `.csv`, `.dat`) | DBMS (MySQL, Oracle, PostgreSQL) |
| :--- | :--- | :--- |
| **Data Redundancy & Inconsistency** | Same data is duplicated across multiple files, causing mismatches when one file updates. | Centralized storage with normalization rules eliminates duplicate records. |
| **Concurrent Access** | Multiple users writing simultaneously corrupts the file or causes race conditions. | Built-in **ACID transactions** and row-level locking safely handle thousands of concurrent users. |
| **Data Searching & Querying** | Must write manual loops to scan line-by-line ($O(n)$ time). | Uses **SQL** and B-Tree indexes to retrieve exact records in milliseconds. |
| **Security & Access Control** | OS-level file permissions only (all-or-nothing access). | Granular role-based permissions (`GRANT` / `REVOKE`) down to specific tables and columns. |
| **Data Integrity** | Programmers must manually validate every data type and constraint in code. | Enforces `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, and `CHECK` constraints automatically. |
| **Backup & Crash Recovery** | Manual file copying; crashes mid-write leave corrupted files. | Automated transaction logs enable point-in-time crash recovery. |

---

## 2. Types of Databases Used with Python

Python follows the **PEP 249 (DB-API 2.0)** standard, allowing consistent code patterns across different database engines:

```text
+-------------------------------------------------------------------+

|                        PYTHON APPLICATION                         |
|           (connect() -> cursor() -> execute() -> close())         |
+---------------------------------+---------------------------------+

                                  |
         +------------------------+------------------------+

         |                                                 |
         v                                                 v
+---------------------------------+   +-----------------------------+

|   RELATIONAL DATABASES (RDBMS)  |   |       NoSQL DATABASES       |
|   (Structured Tables & SQL)     |   |   (Unstructured / JSON)     |
+---------------------------------+   +-----------------------------+

| - MySQL     (mysqlclient/PyMySQL)|  | - MongoDB    (pymongo)      |
| - Oracle    (cx_Oracle/oracledb)|   | - Redis      (redis-py)     |
| - PostgreSQL(psycopg2)          |   | - Cassandra  (cassandra)    |
| - SQLite    (sqlite3 - built-in)|   | - DynamoDB   (boto3)        |
+---------------------------------+   +-----------------------------+
```

---

## 3. Python DB-API Architecture Flow (How Python Talks to a Database)

Every database program in Python follows this exact 6-step lifecycle:

```text
+-------------------+       1. connect()        +-------------------+

|                   | ------------------------> |                   |
|   Python Script   |       2. cursor()         |   Database Engine |
|   (e.g., db.py)   | ------------------------> |   (MySQL/Oracle)  |
|                   |       3. execute(SQL)     |                   |
|                   | ------------------------> |   [world / XE]    |
|                   | <---- 4. fetchall() ----- |   +-----------+   |
|                   |       5. commit()         |   |  emptab   |   |
|                   | ------------------------> |   +-----------+   |
|                   |       6. close()          |                   |
+-------------------+ ------------------------> +-------------------+
```

---

## 4. Installing & Verifying MySQL on Windows

### Step 1: Install MySQL Database Software
1. Download the **MySQL Installer for Windows** from the official MySQL website (`https://mysql.com`).
2. Run the installer and select **Developer Default** (or **Server only** + **MySQL Workbench**).
3. During configuration:
   * Set **Port Number** to `3306` (default).
   * Set the **Root Password** (e.g., `nag123` — remember this for your Python connection string).
   * Configure MySQL Server as a **Windows Service** (`MySQL80`) so it starts automatically.

### Step 2: Verify MySQL in Windows Operating System
1. **Via Windows Services:**
   * Press `Win + R`, type `services.msc`, and press **Enter**.
   * Locate **MySQL80** (or **MySQL**) and confirm its status is **Running**.
2. **Via Command Prompt (`cmd`):**
   ```text
   C:\>mysql -u root -p
   Enter password: ******
   Welcome to the MySQL monitor. Commands end with ; or \g.
   mysql> SHOW DATABASES;
   +--------------------+

   | Database           |
   +--------------------+

   | information_schema |
   | mysql              |
   | performance_schema |
   | sys                |
   | world              |
   +--------------------+
   5 rows in set (0.01 sec)
   ```

### Step 3: Install the Python MySQL Driver (`MySQLdb` / `mysqlclient`)
Open Command Prompt as Administrator and install `mysqlclient` (which provides the `MySQLdb` module):
```text
C:\>pip install mysqlclient
```
*(Alternative pure-Python driver if C++ build tools are missing: `pip install pymysql`)*

### Step 4: Verify the MySQL Interface Installation in Python
Open Python interactive shell and import `MySQLdb`. If no `ModuleNotFoundError` appears, the driver is ready:
```text
C:\>python
>>> import MySQLdb
>>> print(MySQLdb.__version__)
2.2.4
>>> exit()
```

### Step 5: Prepare Sample Database & Table in MySQL
Run these commands inside the `mysql>` prompt before executing Programs 1–7:
```sql
CREATE DATABASE IF NOT EXISTS world;
USE world;

CREATE TABLE emptab (
    eno INT PRIMARY KEY,
    ename VARCHAR(20),
    sal FLOAT
);

INSERT INTO emptab VALUES (1001, 'Nagesh', 7800.00);
INSERT INTO emptab VALUES (1002, 'Ganesh', 8900.50);
INSERT INTO emptab VALUES (1003, 'Vijaya', 9099.99);
INSERT INTO emptab VALUES (1004, 'Reethu', 6799.00);
COMMIT;
```

---

## 5. Working with MySQL from Python (Programs 1–5)

---

### Program 1: Retrieve and display all rows from the `emptab` table using `fetchone()`.

* **Save File As:** `db.py`
* **How to Run:** `python db.py`

```python
# Displaying all rows of emptab using fetchone()
import MySQLdb

# Connect to MySQL database
conn = MySQLdb.connect(host='localhost', database='world', user='root', password='nag123')
print('Connected to MySQL database')

# Prepare a cursor object using cursor() method
cursor = conn.cursor()

# Execute a SQL query using execute() method
cursor.execute("SELECT * FROM emptab")

# Get only one row
row = cursor.fetchone()

# Loop while the row exists
while row is not None:
    print(row)  # Display it
    row = cursor.fetchone()  # Get the next row

# Close cursor and connection
cursor.close()
conn.close()
```

**Output:**
```text
C:\>python db.py
Connected to MySQL database
(1001, 'Nagesh', 7800.0)
(1002, 'Ganesh', 8900.5)
(1003, 'Vijaya', 9099.99)
(1004, 'Reethu', 6799.0)
```

---

### Program 2: Retrieve and display all rows from the `emptab` table using `fetchall()`.

* **Save File As:** `db.py`
* **How to Run:** `python db.py`

```python
# Displaying all rows of emptab v2.0 using fetchall()
import MySQLdb

# Connect to MySQL database
conn = MySQLdb.connect(host='localhost', database='world', user='root', password='nag123')
print('Connected to MySQL database')

# Prepare a cursor object using cursor() method
cursor = conn.cursor()

# Execute a SQL query using execute() method
cursor.execute("SELECT * FROM emptab")

# Get all rows as a tuple of tuples
rows = cursor.fetchall()

# Display the total number of rows
print('Total number of rows =', cursor.rowcount)

# Display the rows from rows object
for row in rows:
    print(row)

# Close connection
cursor.close()
conn.close()
```

**Output:**
```text
C:\>python db.py
Connected to MySQL database
Total number of rows = 4
(1001, 'Nagesh', 7800.0)
(1002, 'Ganesh', 8900.5)
(1003, 'Vijaya', 9099.99)
(1004, 'Reethu', 6799.0)
```

---

### Program 3: Retrieve all rows from `emptab` and display column values in formatted tabular form.

* **Save File As:** `db.py`
* **How to Run:** `python db.py`

```python
# Displaying all rows of emptab v3.0 in tabular format
import MySQLdb

# Connect to MySQL database
conn = MySQLdb.connect(host='localhost', database='world', user='root', password='nag123')
print('Connected to MySQL database')

# Prepare a cursor object using cursor() method
cursor = conn.cursor()

# Execute a SQL query using execute() method
cursor.execute("SELECT * FROM emptab")

# Get all rows
rows = cursor.fetchall()

# Display the number of rows
print('Total number of rows =', cursor.rowcount)

# Display the rows formatted by column index
for row in rows:
    eno = row[0]    # First column value
    ename = row[1]  # Second column value
    sal = row[2]    # Third column value
    print('%-6d %-15s %10.2f' % (eno, ename, sal))

# Close connection
cursor.close()
conn.close()
```

**Output:**
```text
C:\>python db.py
Connected to MySQL database
Total number of rows = 4
1001   Nagesh             7800.00
1002   Ganesh             8900.50
1003   Vijaya             9099.99
1004   Reethu             6799.00
```

---

z = float(input('Enter salary: '))
# Pass eno, name and salary to insert_rows() function
insert_rows(x, y, z)
print()
```
Output:
```text
C:>python db.py
How many rows? 2
Enter eno: 10
Enter name: Venu
Enter salary: 7777.77
1 row inserted...
Enter eno: 11
Enter name: Teja
Enter salary: 7878.78
1 row inserted...
```

## Chapter 24: Python's Database Connectivity (Part 2: Programs 6–12 & Oracle 11g)

---

### Program 6: Delete a row from `emptab` by accepting the employee number.

* **Save File As:** `db.py`
* **How to Run:** `python db.py`

```python
# Deleting a row from emptab depending on eno
import MySQLdb

# Function to delete row from the emptab table
def delete_rows(eno):
    # Connect to MySQL database
    conn = MySQLdb.connect(host='localhost', database='world', user='root', password='nag123')
    cursor = conn.cursor()

    # Prepare SQL query string to delete a row
    str = "DELETE FROM emptab WHERE eno = '%d'"
    args = (eno)

    try:
        # Execute the SQL query
        cursor.execute(str % args)
        # Save the changes to the database
        conn.commit()
        print('1 row deleted...')
    except Exception as e:
        # Rollback if there is any error
        print('Error:', e)
        conn.rollback()
    finally:
        # Close connection
        cursor.close()
        conn.close()

# Enter employee number whose row is to be deleted
x = int(input('Enter eno: '))

# Pass eno to delete_rows() function
delete_rows(x)
```

**Output:**
```text
C:\>python db.py
Enter eno: 1002
1 row deleted...
```

---

### Program 7: Update rows in a table (Increase the salary of an employee by accepting `eno`).

* **Save File As:** `db.py`
* **How to Run:** `python db.py`

```python
# Updating the salary in emptab depending on eno
import MySQLdb

# Function to update row from the emptab table
def update_rows(eno):
    # Connect to MySQL database
    conn = MySQLdb.connect(host='localhost', database='world', user='root', password='nag123')
    cursor = conn.cursor()

    # Prepare SQL query string to update the salary in a row
    str = "UPDATE emptab SET sal = sal + 1000 WHERE eno = '%d'"
    args = (eno)

    try:
        # Execute the SQL query
        cursor.execute(str % args)
        # Save the changes to the database
        conn.commit()
        print('1 row updated...')
    except Exception as e:
        # Rollback if there is any error
        print('Error:', e)
        conn.rollback()
    finally:
        # Close connection
        cursor.close()
        conn.close()

# Enter employee number whose row is to be updated
x = int(input('Enter eno: '))

# Pass eno to update_rows() function
update_rows(x)
```

**Output:**
```text
C:\>python db.py
Enter eno: 1003
1 row updated...
```

---

### Program 8: Creating database tables through Python (`emptab`).

* **Save File As:** `db.py`
* **How to Run:** `python db.py`

```python
# Creating a table by the name emptab in MySQL database
import MySQLdb

# Connect to MySQL database
conn = MySQLdb.connect(host='localhost', database='world', user='root', password='nag123')
print('Connected to MySQL database')

# Prepare a cursor object using cursor() method
cursor = conn.cursor()

# Drop table if it already exists
cursor.execute("DROP TABLE IF EXISTS emptab")

# Prepare SQL string to create a new table
str = "CREATE TABLE emptab(eno INT, ename CHAR(20), sex CHAR(1), sal FLOAT)"

# Execute the query to create the table
cursor.execute(str)
print('Table created...')

# Close connection
cursor.close()
conn.close()
```

**Output & MySQL Verification:**
```text
C:\>python db.py
Connected to MySQL database
Table created...

mysql> DESC emptab;
+-------+----------+------+-----+---------+-------+

| Field | Type     | Null | Key | Default | Extra |
+-------+----------+------+-----+---------+-------+

| eno   | int(11)  | YES  |     | NULL    |       |
| ename | char(20) | YES  |     | NULL    |       |
| sex   | char(1)  | YES  |     | NULL    |       |
| sal   | float    | YES  |     | NULL    |       |
+-------+----------+------+-----+---------+-------+
4 rows in set (0.00 sec)
```

---

### Program 9: Python GUI application (Tkinter) to retrieve and display a row from MySQL.

* **Save File As:** `guiretrieve.py`
* **How to Run:** `python guiretrieve.py` (Ensure `emptab` has matching data like `(1002, 'Lakshmi', 'F', 9900.75)`).

```python
# Retrieving rows from a table in MySQL database - A GUI application
import MySQLdb
from tkinter import *

# Create root window
root = Tk()
root.title("Employee Database Lookup")

# Function that takes employee number and displays the row
def retrieve_rows(eno):
    conn = MySQLdb.connect(host='localhost', database='world', user='root', password='nag123')
    cursor = conn.cursor()

    str_query = "SELECT * FROM emptab WHERE eno = '%d'"
    args = (eno)

    cursor.execute(str_query % args)
    row = cursor.fetchone()

    if row is not None:
        lbl = Label(f, text=row, font=('Arial', 14), fg='darkgreen')
        lbl.place(x=50, y=200)
    else:
        lbl = Label(f, text="Employee not found!", font=('Arial', 14), fg='red')
        lbl.place(x=50, y=200)

    cursor.close()
    conn.close()

# Function that takes input from Entry widget
def display(event):
    val = e1.get()
    lbl = Label(f, text='You entered: ' + val, font=('Arial', 14))
    lbl.place(x=50, y=150)
    retrieve_rows(int(val))

# Create a frame as child to root window
f = Frame(root, height=350, width=600)
f.propagate(0)
f.pack()

# Labels and Entry widget
l1 = Label(f, text='Enter employee number:', font=('Arial', 14))
e1 = Entry(f, width=15, fg='blue', bg='yellow', font=('Arial', 14))

# Bind Enter key to display method
e1.bind("<Return>", display)

l1.place(x=50, y=100)
e1.place(x=300, y=100)

root.mainloop()
```

**Output (`Figure 24.21`):**
```text
C:\>python guiretrieve.py

GUI Window:
+-------------------------------------------------------+

| [Tk] Employee Database Lookup             [_] [□] [X] |
+-------------------------------------------------------+

|                                                       |
|   Enter employee number:    [ 1002          ]         |
|                                                       |
|   You entered: 1002                                   |
|                                                       |
|   (1002, 'Lakshmi', 'F', 9900.75)                     |
|                                                       |
+-------------------------------------------------------+
```

---

## 6. Installing & Verifying Oracle 11g Database on Windows

### Step 1: Install Oracle Database 11g Express Edition (XE)
1. Download **Oracle Database 11g Express Edition (XE)** for Windows (32-bit or 64-bit matching your OS).
2. Extract the archive and run `setup.exe` as Administrator.
3. Accept the license agreement and set the **SYS / SYSTEM password** (e.g., `Nagesh123`).
4. Note the default connection details displayed at the end of installation:
   * **Host:** `localhost`
   * **Port:** `1521` (HTTP Application Express port: `8080`)
   * **Service Name / SID:** `XE`

### Step 2: Verify Oracle Installation in Windows OS
1. **Check Windows Services:**
   * Press `Win + R` -> type `services.msc` -> verify **OracleServiceXE** and **OracleXETNSListener** are **Running**.
2. **Verify via SQL Command Line (`sqlplus`):**
   ```text
   C:\>sqlplus SYSTEM/Nagesh123@localhost

   SQL*Plus: Release 11.2.0.2.0 Production
   Connected to:
   Oracle Database 11g Express Edition Release 11.2.0.2.0 - Production

   SQL> SELECT * FROM v$version;
   ```

### Step 3: Install Oracle Database Driver for Python (`cx_Oracle`)
Install the official Python-Oracle driver using `pip` (make sure your Python bitness—32-bit vs. 64-bit—matches your Oracle Instant Client/XE installation):
```text
C:\>pip install cx_Oracle
```
*(Note: For newer Python 3.10+ and Oracle Cloud/21c+ setups, `pip install oracledb` is the modern drop-in successor to `cx_Oracle`.)*

### Step 4: Verify Driver Installation in Python
```text
C:\>python
>>> import cx_Oracle
>>> print(cx_Oracle.version)
8.3.0
>>> exit()
```

### Step 5: Prepare Sample Table & Stored Procedure in Oracle (`SQL>`)
Run these SQL commands inside `sqlplus` before running Programs 10–12:
```sql
CREATE TABLE emptab (
    eno NUMBER(5) PRIMARY KEY,
    ename VARCHAR2(20),
    sal NUMBER(10, 2)
);

INSERT INTO emptab VALUES (1001, 'Vijaya', 8900.95);
INSERT INTO emptab VALUES (1002, 'Gopal', 6600.55);
INSERT INTO emptab VALUES (1003, 'Sekhar', 9988.00);
INSERT INTO emptab VALUES (1004, 'Vimala', 7870.50);
COMMIT;
```

---

## 7. Working with Oracle Database from Python (Programs 10–12)

---

### Program 10: Connect to Oracle database and retrieve rows from `emptab`.

* **Save File As:** `ora.py`
* **How to Run:** `python ora.py`

```python
# To retrieve all rows of emptab from Oracle database
import cx_Oracle

# Connect to Oracle database ('username/password@host')
conn = cx_Oracle.connect('SYSTEM/Nagesh123@localhost')

# Prepare a cursor object using cursor() method
cursor = conn.cursor()

# Execute a SQL query using execute() method
cursor.execute("SELECT * FROM emptab")

# Get only one row
row = cursor.fetchone()

# Loop while the row exists
while row is not None:
    print(row)  # Display it
    row = cursor.fetchone()  # Get the next row

# Close connection
cursor.close()
conn.close()
```

**Output:**
```text
C:\>python ora.py
(1001, 'Vijaya', 8900.95)
(1002, 'Gopal', 6600.55)
(1003, 'Sekhar', 9988.0)
(1004, 'Vimala', 7870.5)
```

---

### Program 11: Update salary in Oracle `emptab` by accepting `eno` from keyboard.


# Close connection
cursor.close()
conn.close()

Enter employee number whose row is to be updated

x = int(input('Enter eno: '))

Pass eno to update_rows() function

update_rows(x)
```
Output:
text C:\>python proc.py Enter eno: 1002 The incremented salary for emp id 1002 is 8600.55 





Stored procedures in databases like Oracle and MySQL are precompiled SQL and procedural code blocks (such as PL/SQL in Oracle) saved directly inside the database server so applications can call them by name instead of sending raw SQL queries repeatedly.
Think of a stored procedure like a Python function saved inside your database: you pass inputs (IN), the database runs the logic internally, and it hands back outputs (OUT).

How a Stored Procedure Works (Architecture)

Hide Code
ASCII
+-------------------+                                       +-----------------------+

|                   |  1. callproc('myproc', [1002, isal])  |                       |
|   Python Script   | ------------------------------------> |   Database Engine     |
|   (Application)   |     (Sends only name + parameters)    |   (Oracle / MySQL)    |
|                   |                                       |                       |
|                   |                                       |  [Stored Procedure]   |
|                   |                                       |   - Runs UPDATE       |
|                   |                                       |   - Runs SELECT       |
|                   |  2. Returns [1002, 8600.55]           |   - Commits changes   |
|   Prints Result   | <------------------------------------ |                       |
+-------------------+                                       +-----------------------+
Use code with caution.

Key Parameter Modes


Parameter Type	Direction	Purpose	Python Equivalent (cx_Oracle)
IN	Application → Database	Passes input values into the procedure (e.g., employee ID 1002).	Plain Python value (1002)
OUT	Database → Application	Returns a calculated or fetched value back to Python (e.g., updated salary).	cursor.var(cx_Oracle.NUMBER)
IN OUT	Both Directions	Passes a value in, modifies it inside the procedure, and returns the updated value.	cursor.var(...) initialized with a value

Key Parameter ModesExport to Sheets
Created a new spreadsheetCreated a new spreadsheet
Open Sheets

Why Developers Use Stored Procedures

• Faster Performance (Precompiled): Regular SQL queries sent from Python must be parsed, compiled, and optimized every time. Stored procedures are compiled once and cached in the database's memory.
• Lower Network Traffic: Instead of sending 5 separate SQL statements over the network (and waiting for 5 round-trips), Python makes one callproc() call.
• Stronger Security & SQL Injection Prevention: Users can be granted permission to execute a specific procedure without giving them direct INSERT, UPDATE, or DELETE access to the underlying tables.
• Centralized Business Logic: If three different apps (a Python script, a web dashboard, and a mobile app) all update employee salaries, putting the calculation inside a stored procedure ensures every app follows the exact same rule.

When to Avoid Them

• Harder Version Control & Testing: Unlike Python files in GitHub, database procedures live inside the database server, making code reviews and automated unit testing harder.
• Database Lock-in: Oracle's PL/SQL syntax differs from MySQL's procedural syntax, so migrating between databases requires rewriting procedures.
