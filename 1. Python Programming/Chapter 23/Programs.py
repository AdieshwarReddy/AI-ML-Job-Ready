# Chapter 23: Networking in Python (Programs 1–14)

---

### Program 1: A Python program to find the IP address of a website.

* **Save File As:** `ip.py`
* **How to Run:** Run `python ip.py` in your terminal/command prompt (requires an active internet connection).

```python
# Knowing IP address of a website
import socket

# Take the server name
host = 'www.google.co.in'

try:
    # Know the IP address of the website
    addr = socket.gethostbyname(host)
    print('IP Address =', addr)
except socket.gaierror:
    # If get address info error occurs
    print('The website does not exist')
```

**Output:**
```text
C:\>python ip.py
IP Address = 216.58.221.35
```

---

### Program 2: A Python program to retrieve different parts of a URL and display them.

* **Save File As:** `urlparse.py`
* **How to Run:** Run `python urlparse.py` in your terminal.

```python
# To find different parts of URL
import urllib.parse

# Take any URL
url = 'http://dreamtechpress.com'

# Get a tuple with parts of the URL
tpl = urllib.parse.urlparse(url)

# Display the contents of the tuple
print(tpl)

# Display different parts of the URL
print('Scheme =', tpl.scheme)
print('Net location =', tpl.netloc)
print('Path =', tpl.path)
print('Parameters =', tpl.params)
print('Port number =', tpl.port)
print('Total url =', tpl.geturl())
```

**Output:**
```text
C:\>python urlparse.py
ParseResult(scheme='http', netloc='www.dreamtechpress.com:80', path='/engineering/computer-science.html', params='', query='', fragment='')
Scheme = http
Net location = www.dreamtechpress.com:80
Path = /engineering/computer-science.html
Parameters = 
Port number = 80
Total url = http://dreamtechpress.com
```

---

### Program 3: A Python program that reads the source code of a Web page.

* **Save File As:** `pageread.py`
* **How to Run:** Run `python pageread.py` in your terminal (requires internet access).

```python
# Reading source code of a website page from Internet
import urllib.request

# Store the URL of the page into file object
file = urllib.request.urlopen("https://www.python.org/")

# Read data from file and display
print(file.read())
```

**Output:**
```text
C:\>python pageread.py
b'<!doctype html>\n<!--[if lt IE 7]><html class="no-js ie6 lt-ie7 lt-ie8 lt-ie9"><![endif]-->\n...
<title>Welcome to Python.org</title>\n...</html>'
```

---

### Program 4: A Python program to download a Web page from the Internet and save it into our computer.

* **Save File As:** `pageread1.py` (Generates `myfile.html` in the same directory)
* **Step-by-Step Execution:**
  1. Save the code as `pageread1.py`.
  2. Run `python pageread1.py` in the command prompt.
  3. Open the newly created `myfile.html` file in any web browser to view the downloaded page.

```python
# Reading a website page from Internet and saving it in our system
import urllib.request

try:
    # Store the URL of the page into file object
    file = urllib.request.urlopen("https://www.python.org/")

    # Read data from file and store into content object
    content = file.read()
except urllib.error.HTTPError:
    print('The web page does not exist')
    exit()

# Open a file for writing
f = open('myfile.html', 'wb')

# Write content into the file
f.write(content)

# Close the file
f.close()
```

**Output (`Figure 23.3` - Saved `myfile.html` rendered in Browser):**
```text
C:\>python pageread1.py

Browser Preview (myfile.html):
+-------------------------------------------------------------------+

| [Browser] file:///C:/myfile.html                      [_] [□] [X] |
+-------------------------------------------------------------------+

|  Python | PSF | Docs | PyPI | Jobs | Community                    |
|-------------------------------------------------------------------|
|  [ python™ ]                           [ Search This Site ] [GO]  |
|                                                                   |
|  +-------------------------------------------------------------+  |
|  | # Python 3: Fibonacci series up to n                        |  |
|  | >>> def fib(n):                                             |  |
|  | ...     a, b = 0, 1                                         |  |
|  +-------------------------------------------------------------+  |
+-------------------------------------------------------------------+
```

---

### Program 5: A Python program to download an image from the Internet into our computer system.

* **Save File As:** `imageread.py` (Generates `myimage.jpg` in the same directory)
* **Step-by-Step Execution:**
  1. Save the code as `imageread.py`.
  2. Run `python imageread.py` in the terminal.
  3. Check your current folder for `myimage.jpg` and open it with an image viewer.

```python
# Downloading an image from Internet
import urllib.request

# Copy the image URL
url = "http://stuffpoint.com"

# Download the image as myimage.jpg in current directory
download = urllib.request.urlretrieve(url, "myimage.jpg")
```

**Output (`Figure 23.4` - Saved `myimage.jpg`):**
```text
C:\>python imageread.py

Image Viewer (myimage.jpg):
+---------------------------------------------------+

| [Photos] myimage.jpg                  [_] [□] [X] |
+---------------------------------------------------+

|                 .  *  .     *                     |
|            *        .         .                   |
|      /\        /\          /\                     |
|     /  \  /\  /  \   /\   /  \  (Nature Wallpaper)|
|  __/____\/__\/____\_/__\_/____\_________________  |
|  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~  |
+---------------------------------------------------+
```

---

### Program 6 & Program 7: TCP/IP Server and Client Communication

#### Architecture Diagram (TCP/IP Socket Flow):
```text
+-----------------------+                       +-----------------------+

|   TCP Server          |                       |   TCP Client          |
|   (Server1.py)        |                       |   (Client1.py)        |
+-----------------------+                       +-----------------------+

| 1. socket()           |                       | 1. socket()           |
| 2. bind(localhost,5000)|                      |                       |
| 3. listen(1)          |                       |                       |
| 4. accept() [Waits]   | <---- Connection ---- | 2. connect(host,5000) |
| 5. c.send(messages)   | ----> Data Bytes ---> | 3. s.recv(1024)       |
| 6. c.close()          |                       | 4. s.close()          |
+-----------------------+                       +-----------------------+
```

#### Program 6: TCP/IP Server Program
* **Save File As:** `Server1.py`

```python
# A TCP/IP server that sends messages to client
import socket

# Take the server name and port number
host = 'localhost'
port = 5000

# Create a socket at server side using TCP/IP protocol
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket with server and port number
s.bind((host, port))

# Allow maximum 1 connection to the socket
s.listen(1)

# Wait till a client accepts connection
c, addr = s.accept()

# Display client address
print("Connection from:", str(addr))

# Send messages to the client after encoding into binary string
c.send(b"Hello client, how are u")
msg = "Bye!"
c.send(msg.encode())

# Disconnect the server
c.close()
```

#### Program 7: TCP/IP Client Program
* **Save File As:** `Client1.py`
* **Step-by-Step Execution:**
  1. Open **Terminal Window 1** and run `python Server1.py` (it will wait for a client).
  2. Open **Terminal Window 2** and run `python Client1.py`.
  3. View the connection log on Terminal 1 and received messages on Terminal 2.

```python
# A TCP/IP client that receives messages from server
import socket

# Take the server name and port number
host = 'localhost'
port = 5000

# Create a client-side socket using TCP/IP protocol
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect it to server and port number
s.connect((host, port))

# Receive message string from server, at a time 1024 B
msg = s.recv(1024)

# Repeat as long as message strings are not empty
while msg:
    print('Received:', msg.decode())
    msg = s.recv(1024)

# Disconnect the client
s.close()
```

**Output (`Figure 23.5`):**
```text
Terminal 1 (Server):
F:\py>python Server1.py
Connection from: ('127.0.0.1', 59263)

Terminal 2 (Client):
F:\py>python Client1.py
Received: Hello client, how are u
Received: Bye!
```

## Chapter 23: Networking in Python (Programs 8–14)

---

### Program 8 & Program 9: UDP Server and Client Communication

#### Architecture Diagram (UDP Connectionless Flow):
```text
+-----------------------+                       +-----------------------+

|   UDP Server          |                       |   UDP Client          |
|   (Server2.py)        |                       |   (Client2.py)        |
+-----------------------+                       +-----------------------+

| 1. socket(SOCK_DGRAM) |                       | 1. socket(SOCK_DGRAM) |
|                       |                       | 2. bind(localhost,5000)|
| 2. time.sleep(5)      |                       | 3. recvfrom() [Waits] |
| 3. s.sendto(msg, addr)| === UDP Datagrams ==> | 4. Prints messages    |
| 4. s.close()          |                       | 5. settimeout(5)      |
|                       |                       | 6. Exits on timeout   |
+-----------------------+                       +-----------------------+
```

#### Program 8: UDP Server Program
* **Save File As:** `Server2.py`

```python
# A UDP server that sends messages to client
import socket
import time

# Take the server name and port number
host = 'localhost'
port = 5000

# Create a socket at server side to use UDP protocol
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Let the server wait for 5 seconds
time.sleep(5)

# Send messages to the client after encoding into binary string
s.sendto(b"Hello client, how are u", (host, port))
msg = "Bye!"
s.sendto(msg.encode(), (host, port))

# Disconnect the server
s.close()
```

#### Program 9: UDP Client Program
* **Save File As:** `Client2.py`
* **Step-by-Step Execution:**
  1. Open **Terminal Window 1** and run `python Client2.py` first so it binds to port `5000` and waits.
  2. Open **Terminal Window 2** and run `python Server2.py`.
  3. After 5 seconds, `Server2.py` sends the datagrams, `Client2.py` displays them, waits 5 seconds for any further packets, and terminates on timeout.

```python
# A UDP client that receives messages from server
import socket

# Take the server name and port number
host = 'localhost'
port = 5000

# Create a client-side socket that uses UDP protocol
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Connect it to server with host name and port number
s.bind((host, port))

# Receive message string from server, at a time 1024 B
msg, addr = s.recvfrom(1024)

try:
    # Let the socket block after 5 seconds if the server disconnects
    s.settimeout(5)

    # Repeat as long as message strings are not empty
    while msg:
        print('Received:', msg.decode())
        msg, addr = s.recvfrom(1024)
except socket.timeout:
    print('Time is over and hence terminating...')

# Disconnect the client
s.close()
```

**Output (`Figure 23.6`):**
```text
Terminal 2 (Server):
F:\py>python Server2.py
F:\py>

Terminal 1 (Client):
F:\py>python Client2.py
Received: Hello client, how are u
Received: Bye!
Time is over and hence terminating...
F:\py>
```

---

### Program 10 & Program 11: File Server and File Client

#### Architecture Diagram (File Transfer Flow):
```text
+-----------------------+                       +-----------------------+

|   File Server         |                       |   File Client         |
|   (Fileserver.py)     |                       |   (Fileclient.py)     |
+-----------------------+                       +-----------------------+

| 1. bind & listen(6767)|                       | 1. connect(host,6767) |
| 2. accept()           | <---- Connection ---- | 2. input("filename")  |
| 3. recv(1024) [fname] | <---- "myfile.txt" -- | 3. send(filename)     |
| 4. open(fname, 'rb')  |                       |                       |
| 5. c.send(content)    | ----> File Bytes ---> | 4. recv(1024) & print |
| 6. c.close()          |                       | 5. s.close()          |
+-----------------------+                       +-----------------------+
```

#### Program 10: File Server Program
* **Save File As:** `Fileserver.py` (Ensure a sample text file like `myfile.txt` exists in the same directory)

```python
# A server that sends file contents to client
import socket

# Take server name and port number
host = 'localhost'
port = 6767

# Create a TCP socket
s = socket.socket()

# Bind socket to host and port number
s.bind((host, port))

# Maximum 1 connection is accepted
s.listen(1)

# Wait till client accepts a connection
c, addr = s.accept()
print('A client accepted connection')

# Accept file name from client
fname = c.recv(1024)

# Convert file name into a normal string
fname = str(fname.decode())
print("File name received from client:", fname)

try:
    # Open the file at server side
    f = open(fname, 'rb')
    # Read content of the file
    content = f.read()
    # Send file content to client
    c.send(content)
    print('File content sent to client')
    # Close the file
    f.close()
except FileNotFoundError:
    c.send(b'File does not exist')

# Disconnect server
c.close()
```

#### Program 11: File Client Program
* **Save File As:** `Fileclient.py`
* **Step-by-Step Execution:**
  1. Create a sample file `myfile.txt` in your working directory (`F:\py`).
  2. Open **Terminal Window 1** and run `python Fileserver.py`.
  3. Open **Terminal Window 2** and run `python Fileclient.py`.
  4. Type `myfile.txt` when prompted; the server reads the file and streams its contents back to the client.

```python
# A client that sends and receives data
import socket

# Take server name and port number
host = 'localhost'
port = 6767

# Create a TCP socket
s = socket.socket()

# Connect to server
s.connect((host, port))

# Type file name from the keyboard
filename = input("Enter filename: ")

# Send the file name to the server
s.send(filename.encode())

# Receive file content from server
content = s.recv(1024)
print(content.decode())

# Disconnect the client
s.close()
```

**Output (`Figure 23.7`):**
```text
Terminal 1 (File Server):
F:\py>python Fileserver.py
A client accepted connection
File name received from client: myfile.txt
File content sent to client
F:\py>

Terminal 2 (File Client):
F:\py>python Fileclient.py
Enter filename: myfile.txt
This is a sample text file.
Python is an object oriented programming language.
Python is a programming language that lets you work quickly
and integrate systems more effectively.
F:\py>
```

---

### Program 12 & Program 13: Two-Way Chat Server and Client

#### Architecture Diagram (Two-Way Chat Loop):
```text
+-----------------------+                       +-----------------------+

|   Chat Server         |                       |   Chat Client         |
|   (Chatserver.py)     |                       |   (Chatclient.py)     |
+-----------------------+                       +-----------------------+

| 1. bind & listen(9000)|                       | 1. connect(host,9000) |
| 2. accept()           | <---- Connection ---- |                       |
|                       |                       | 2. input("Enter data")|
| 3. data = c.recv()    | <---- Message 1 ----- | 3. s.send(str)        |
| 4. input("Response")  |                       |                       |
| 5. c.send(data1)      | ----- Response 1 ---> | 4. data = s.recv()    |
|    [Loops until empty]| <---- "exit" closes - |    [Loops until exit] |
+-----------------------+                       +-----------------------+
```

#### Program 12: Basic Chat Server Program
* **Save File As:** `Chatserver.py`

```python
# A server that receives and sends messages - save this as Chatserver.py
import socket

host = '127.0.0.1'
port = 9000

# Create server-side socket
s = socket.socket()
s.bind((host, port))

# Number of connections is 1 only
s.listen(1)

# Wait till a client connects
c, addr = s.accept()
print("A client connected")

# Server runs continuously
while True:
    # Receive data from client
    data = c.recv(1024)
    # If client sends empty string, come out
    if not data:
        break
    print("From client:", str(data.decode()))

    # Enter response data from server
    data1 = input("Enter response: ")

    # Send that data to client
    c.send(data1.encode())

# Close connection
c.close()
```

#### Program 13: Basic Chat Client Program
* **Save File As:** `Chatclient.py`
* **Step-by-Step Execution:**
  1. Open **Terminal Window 1** and run `python Chatserver.py`.
  2. Open **Terminal Window 2** and run `python Chatclient.py`.
  3. Type messages back and forth between the client and server terminals; type `exit` in the client terminal to close the session.

```python
# A client that sends and receives messages - save this code as Chatclient.py
import socket

host = '127.0.0.1'
port = 9000

# Create client-side socket
s = socket.socket()
s.connect((host, port))

# Enter data at client
str = input("Enter data: ")

# Continue as long as exit is not entered by user
while str != 'exit':
    # Send data from client to server
    s.send(str.encode())

    # Receive the response data from server
    data = s.recv(1024)
    data = data.decode()
    print("From server:", data)

    # Enter data
    str = input("Enter data: ")

# Close connection
s.close()
```

**Output (`Figure 23.8`):**
```text
Terminal 1 (Chat Server):
F:\py>python Chatserver.py
A client connected
From client: Hello, is there any one?
Enter response: Yes, I am Ramya here.
From client: Very nice to meet you.
Enter response: Have a nice time.
F:\py>



Terminal 2 (Chat Client):
F:\py>python Chatclient.py
Enter data: Hello, is there any one?
From server: Yes, I am Ramya here.
Enter data: Very nice to meet you.
From server: Have a nice time.
Enter data: exit
F:\py>
```

Program 14: A Python program to send email to any mail address using SMTP.

• Save File As: mail.py
• Step-by-Step Execution:
	1. Replace fromaddr, toaddr, and "mypassword" (use a Google App Password if 2-Step Verification is enabled on Gmail).
	2. Ensure an active internet connection is available.
	3. Run python mail.py in your terminal.

SMTP Email Flow Diagram:

```text
+------------------+      TLS (Port 587)      +-----------------------+      +------------------+
| Python Script    | -----------------------> | Gmail SMTP Server     | ---> | Recipient Inbox  |
| (mail.py)        |  login() + send_message  | (gmail.com)      |      | (Rediffmail/etc) |
+------------------+                          +-----------------------+      +------------------+
```
```python

Sending email using a Python program

import smtplib
from email.mime.text import MIMEText

First type the body text for our mail

body = '''This is my test mail. This is sent to you from my Python program. I think you appreciated me.'''

Create MIMEText class object with body text

msg = MIMEText(body)

From which address the mail is sent

fromaddr = "nagesh.faculty@gmail.com"

To which address the mail is sent

toaddr = "nageswara.r@rediffmail.com"

Store the addresses into msg object

msg['From'] = fromaddr
msg['To'] = toaddr
msg['Subject'] = "HAI FRIEND"

Connect to gmail.com server using 587 port number

server = smtplib.SMTP('gmail.com', 587)

Put the SMTP connection in TLS mode

server.starttls()

Login to the server with your correct password (or App Password)

server.login(fromaddr, "mypassword")

Send the message to the server

server.send_message(msg)
print('Mail sent...')

Close connection with server

server.quit()
```
Output (Figure 23.9):
```text
Console Output:
C:>python mail.py
Mail sent...
Recipient Inbox Preview:
+-------------------------------------------------------------------+
| Rediffmail - Inbox: Read Mail                                     |
+-------------------------------------------------------------------+
| From:    nagesh.faculty@gmail.com                                 |
| Subject: HAI FRIEND                                               |
| Date:    Sun, 08 May 2016 21:23:38 IST                            |
|-------------------------------------------------------------------|
| This is my test mail. This is sent to you from my Python program. |
| I think you appreciated me.                                       |
+-------------------------------------------------------------------+
```
