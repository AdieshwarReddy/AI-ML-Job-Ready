
# Chapter 22: Graphical User Interface (GUI) in Python (Programs 1–22)

---

### Program 1: A Python program to create a root window or top-level window.

```python
# Import all components from tkinter
from tkinter import *

# Create the root window
root = Tk()

# Wait and watch for any events that may take place in the root window
root.mainloop()
```

**Output (`Figure 22.1`):**
```text
F:\py>python root.py

+-----------------------------------+

| [Tk]  tk              [_] [□] [X] |
+-----------------------------------+

|                                   |
|                                   |
|         (Empty Root Window)       |
|                                   |
|                                   |
+-----------------------------------+
```

---

### Program 2: A Python program to create a root window with some options (Title, Size, Icon).

```python
from tkinter import *

# Create top-level window
root = Tk()

# Set window title
root.title("My window")

# Set window size
root.geometry("400x300")

# Set window icon
root.wm_iconbitmap('image.ico')

# Display window and wait for any events
root.mainloop()
```

**Output:**
```text
+-------------------------------------------+

| [Icon] My window              [_] [□] [X] |
+-------------------------------------------+

|                                           |
|                                           |
|           (400 x 300 Window)              |
|                                           |
|                                           |
+-------------------------------------------+
```

---

### Program 3: A Python program to know the available font families.

```python
from tkinter import *
from tkinter import font

# Create root window
root = Tk()

# Get all the supported font families
list_fonts = list(font.families())

# Display them
print(list_fonts)
```

**Output (`Figure 22.3`):**
```text
F:\py>python fonts.py
['System', 'Terminal', 'Fixedsys', 'Modern', 'Roman', 'Script', 'Courier', 
 'MS Serif', 'MS Sans Serif', 'Small Fonts', 'Arial', 'Calibri', 'Cambria', 
 'Candara', 'Comic Sans MS', 'Consolas', 'Constantia', 'Corbel', 'Courier New', 
 'Gabriola', 'Gadugi', 'Georgia', 'Impact', 'Lucida Console', 'Segoe UI', 
 'Tahoma', 'Times New Roman', 'Trebuchet MS', 'Verdana', 'Wingdings', ...]
```

---

### Program 4: A GUI program that demonstrates the creation of various shapes in a Canvas.

```python
from tkinter import *

# Create root window
root = Tk()

# Create Canvas as a child to root window
c = Canvas(root, bg="blue", height=700, width=1200, cursor='pencil')

# Create a line in the canvas
id = c.create_line(50, 50, 200, 50, 200, 150, width=4, fill="white")

# Create an oval in the canvas
id = c.create_oval(100, 100, 400, 300, width=5, fill="yellow", outline="red", activefill="green")

# Create a polygon in the canvas
id = c.create_polygon(10, 10, 200, 200, 300, 200, width=3, fill="green", outline="red", smooth=1, activefill="lightblue")

# Create a rectangle in the canvas
id = c.create_rectangle(500, 200, 700, 600, width=2, fill="gray", outline="black", activefill="yellow")

# Create some text in the canvas
fnt = ('Times', 40, 'bold italic underline')
id = c.create_text(500, 100, text="My Canvas", font=fnt, fill="yellow", activefill="green")

# Add canvas to the root window
c.pack()

# Wait for any events
root.mainloop()
```

**Output (`Figure 22.5`):**
```text
+-------------------------------------------------------------------+

| [Tk] tk                                               [_] [□] [X] |
+-------------------------------------------------------------------+

|  (Blue Background Canvas: 1200 x 700)                             |
|    \                                                              |
|     +------- (White Line)         My Canvas (Yellow Bold Text)    |
|     |   .---------.                                               |
|     |  /  Yellow   \              +-------------+                 |
|     v (    Oval     )             |             |                 |
|        \           /              |    Gray     |                 |
|         '---------'               |  Rectangle  |                 |
|        (Smooth Green              |             |                 |
|           Polygon)                +-------------+                 |
+-------------------------------------------------------------------+
```

---

### Program 5: A Python program to create arcs in different shapes.

```python
from tkinter import *

# Create root window
root = Tk()

# Create Canvas as a child to root window
c = Canvas(root, bg="white", height=700, width=1200)

# Create arcs in the canvas
id = c.create_arc(100, 100, 400, 300, width=3, start=270, extent=180, outline="red", style="arc")
id = c.create_arc(500, 100, 800, 300, width=3, start=90, extent=180, outline="red", style="arc")
id = c.create_arc(100, 400, 400, 600, width=3, start=0, extent=180, outline="blue", style="arc")
id = c.create_arc(500, 400, 800, 600, width=3, start=180, extent=180, outline="blue", style="arc")
id = c.create_arc(900, 400, 1200, 600, width=3, start=90, extent=90, outline="black", style="arc")

# Add canvas to the root
c.pack()

# Wait for any events
root.mainloop()
```

**Output (`Figure 22.8`):**
```text
+-------------------------------------------------------------------+

| [Tk] tk                                               [_] [□] [X] |
+-------------------------------------------------------------------+

|  (White Canvas)                                                   |
|                                                                   |
|        )  (270°, ext 180°)           (  (90°, ext 180°)           |
|       )     [Red Arc]               (     [Red Arc]               |
|        )                             (                            |
|                                                                   |
|       .---. (0°, ext 180°)                                        |
|      /     \ [Blue Arc]           \     / [Blue Arc]     / (90°)  |
|                                    '---' (180°, ext 180) [Black]  |
+-------------------------------------------------------------------+
```

---

### Program 6: A Python program to display images in the canvas.

```python
from tkinter import *

# Create root window
root = Tk()

# Create Canvas as a child to root window
c = Canvas(root, bg="white", height=700, width=1200)

# Copy images into files
file1 = PhotoImage(file="cat.gif")
file2 = PhotoImage(file="puppy.gif")

# Display the image in the canvas in NE direction
# When mouse is placed on cat image, we can see puppy image
id = c.create_image(500, 200, anchor=NE, image=file1, activeimage=file2)

# Display some text below the image
id = c.create_text(500, 500, text="This is a thrilling photo", font=('Helvetica', 30, 'bold'), fill="blue")

# Add canvas to the root
c.pack()

# Wait for any events
root.mainloop()
```

**Output (`Figure 22.10`):**
```text
+-------------------------------------------------------------------+

| [Tk] tk                                               [_] [□] [X] |
+-------------------------------------------------------------------+

|                                                                   |
|                       +-------------------+                       |
|                       |    /\_/\          |                       |
|                       |   ( o.o )  [Cat]  |  <-- Hover shows      |
|                       |    > ^ <          |      puppy.gif        |
|                       +-------------------+                       |
|                                                                   |
|                    This is a thrilling photo                      |
|                                                                   |
+-------------------------------------------------------------------+
```

---

### Program 7: A Python program to display a drawing in the canvas (House, Bushes, Moon).

```python
from tkinter import *

# Create root window
root = Tk()

# Create Canvas as a child to root window. Background color is dark blue.
c = Canvas(root, bg="#091e42", height=700, width=1200)

# Create the house
c.create_polygon(600, 250, 700, 200, 800, 250, 800, 400, 600, 400, width=2, fill="yellow", outline="red")
c.create_line(600, 250, 800, 250, width=2, fill="red")
c.create_rectangle(650, 275, 750, 375, fill="red")

# Create 3 bushes at left side of house
x1, y1 = 0, 350
x2, y2 = 200, 450
for i in range(3):
    c.create_arc(x1, y1, x2, y2, start=0, extent=180, fill="green")
    x1 += 200
    x2 += 200

# Create 2 bushes at right side of house
c.create_arc(800, 350, 1000, 450, start=0, extent=180, fill="green")
c.create_arc(1000, 350, 1200, 450, start=0, extent=180, fill="green")

# Display image
file1 = PhotoImage(file="moon.gif")
c.create_image(10, 100, anchor=NW, image=file1)

# Display some text below the image
id = c.create_text(600, 600, text="My Happy Home!", font=('Helvetica', 30, 'bold'), fill="magenta")

# Add canvas to the root
c.pack()

# Wait for any events
root.mainloop()
```

**Output (`Figure 22.11`):**
```text
+-------------------------------------------------------------------+

| [Tk] tk                                               [_] [□] [X] |
+-------------------------------------------------------------------+


|  (Dark Blue Night Sky: #091e42)                                   |
|   (Moon)                                   /\                     |
|                                           /  \  (Yellow Roof)     |
|                                          /\                   |
|                                          | [] | (Yellow House &   |
|    .--.   .--.   .--.                    | [] |  Red Door)        |
|   /    \ /    \ /    \  (Green Bushes)   ||   .--.   .--.     |
|  ------------------------------------------------/-----/------- |
|                                                                   |
|                         My Happy Home!                            |
+-------------------------------------------------------------------+
```

Program 8: A GUI program to display a frame in the root window.

```python
from tkinter import *

Create root window

root = Tk()

Give a title for root window

root.title("My Frame")

Create a frame as child to root window

f = Frame(root, height=400, width=500, bg="yellow", cursor="cross")

Attach the frame to root window

f.pack()

Let the root window wait for any events

root.mainloop()
```
Output (Figure 22.12):
```text
F:\py>python frame.py
+-------------------------------------------+
| [Tk] My Frame                 [_] [□] [X] |
+-------------------------------------------+
| ::::::::::::::::::::::::::::::::::::::::: |
| ::::::::::::::::::::::::::::::::::::::::: |
| ::::::: (Yellow Frame: 500 x 400) ::::::: |
| ::::::::::: (Cursor: Cross +) ::::::::::: |
| ::::::::::::::::::::::::::::::::::::::::: |
| ::::::::::::::::::::::::::::::::::::::::: |
+-------------------------------------------+
```

## Chapter 22: Graphical User Interface (GUI) in Python (Programs 9–16)

---

### Program 9: A Python program to create a push button and bind it with an event handler function.

```python
from tkinter import *

# Method to be called when the button is clicked
def buttonClick(self):
    print('You have clicked me')

# Create root window
root = Tk()

# Create frame as child to root window
f = Frame(root, height=200, width=300)

# Let the frame not shrink
f.propagate(0)

# Attach the frame to root window
f.pack()

# Create a push button as child to frame
b = Button(f, text='My Button', width=15, height=2, bg='yellow', fg='blue',
           activebackground='green', activeforeground='red')

# Attach button to the frame
b.pack()

# Bind the left mouse button with the method to be called
b.bind("<Button-1>", buttonClick)

# The root window handles the mouse click event
root.mainloop()
```

**Output (`Figure 22.13`):**
```text
GUI Window:
+-----------------------------------+

| [Tk] tk               [_] [□] [X] |
+-----------------------------------+

|                                   |
|          +-------------+          |
|          |  My Button  |          |
|          +-------------+          |
|                                   |
+-----------------------------------+

Console Output (on click):
F:\py>python button.py
You have clicked me
```

> **Note:** In the preceding program, we can eliminate the `bind()` method and use the `command` option to link the push button directly with the event handler function, and organize the code inside a class as shown in **Program 10**.

---

### Program 10: A Python program to create a push button and bind it with an event handler function using the `command` option.

```python
from tkinter import *

class MyButton:
    # Constructor
    def __init__(self, root):
        # Create a frame as child to root window
        self.f = Frame(root, height=200, width=300)
        # Let the frame not shrink
        self.f.propagate(0)
        # Attach the frame to root window
        self.f.pack()

        # Create a push button as child to frame and bind it to buttonClick method
        self.b = Button(self.f, text='My Button', width=15, height=2,
                        bg='yellow', fg='blue', activebackground='green',
                        activeforeground='red', command=self.buttonClick)
        # Attach button to the frame
        self.b.pack()

    # Method to be called when the button is clicked
    def buttonClick(self):
        print('You have clicked me')

# Create root window
root = Tk()

# Create an object to MyButton class
b = MyButton(root)

# The root window handles the mouse click event
root.mainloop()
```

**Output:**
```text
GUI Window:
+-----------------------------------+

| [Tk] tk               [_] [□] [X] |
+-----------------------------------+

|                                   |
|          +-------------+          |
|          |  My Button  |          |
|          +-------------+          |
|                                   |
+-----------------------------------+

Console Output (on click):
F:\py>python button2.py
You have clicked me
```

---

### Program 11: A Python program to create three push buttons and change the background of the frame according to the button clicked by the user.

```python
from tkinter import *

class MyButton:
    # Constructor
    def __init__(self, root):
        # Create a frame as child to root window
        self.f = Frame(root, height=400, width=500)
        # Let the frame not shrink
        self.f.propagate(0)
        # Attach the frame to root window
        self.f.pack()

        # Create 3 push buttons and bind them to buttonClick method and pass a number
        self.b1 = Button(self.f, text='Red', width=15, height=2,
                         command=lambda: self.buttonClick(1))
        self.b2 = Button(self.f, text='Green', width=15, height=2,
                         command=lambda: self.buttonClick(2))
        self.b3 = Button(self.f, text='Blue', width=15, height=2,
                         command=lambda: self.buttonClick(3))

        # Attach buttons to the frame
        self.b1.pack()
        self.b2.pack()
        self.b3.pack()

    # Method to be called when the button is clicked
    def buttonClick(self, num):
        # Set the background color of frame depending on the button clicked
        if num == 1:
            self.f["bg"] = 'red'
        if num == 2:
            self.f["bg"] = 'green'
        if num == 3:
            self.f["bg"] = 'blue'

# Create root window
root = Tk()

# Create an object to MyButton class
mb = MyButton(root)

# The root window handles the mouse click event
root.mainloop()
```

**Output:**
```text
+-------------------------------------------+

| [Tk] tk                       [_] [□] [X] |
+-------------------------------------------+

|              +-------------+              |
|              |     Red     |              |
|              +-------------+              |
|              +-------------+              |
|              |    Green    |              |
|              +-------------+              |
|              +-------------+              |
|              |    Blue     |              |
|              +-------------+              |
|   (Frame bg changes to clicked color)     |
+-------------------------------------------+
```

---

### Program 12: A Python program to display a label upon clicking a push button.

```python
from tkinter import *

class MyButtons:
    # Constructor
    def __init__(self, root):
        # Create a frame as child to root window
        self.f = Frame(root, height=350, width=500)
        # Let the frame not shrink
        self.f.propagate(0)
        # Attach the frame to root window
        self.f.pack()

        # Create a push button and bind it to buttonClick method
        self.b1 = Button(self.f, text='Click Me', width=15, height=2,
                         command=self.buttonClick)

        # Create another button that closes the root window upon clicking
        self.b2 = Button(self.f, text='Close', width=15, height=2,
                         command=quit)

        # Attach buttons to the frame
        self.b1.grid(row=0, column=1)
        self.b2.grid(row=0, column=2)

    # The event handler method
    def buttonClick(self):
        # Create a label with some text
        self.lbl = Label(self.f, text="Welcome to Python", width=20, height=2,
                         font=('Courier', -30, 'bold underline'), fg='blue')
        # Attach the label in the frame
        self.lbl.grid(row=2, column=0)

# Create root window
root = Tk()

# Create an object to MyButtons class
mb = MyButtons(root)

# The root window handles the mouse click event
root.mainloop()
```

**Output (`Figure 22.19`):**
```text
+-------------------------------------------------------+

| [Tk] tk                                   [_] [□] [X] |
+-------------------------------------------------------+

|                 +------------+ +------------+         |
|                 |  Click Me  | |   Close    |         |
|                 +------------+ +------------+         |
|                                                       |
|   Welcome to Python                                   |
|   =================                                   |
+-------------------------------------------------------+
```

---

### Program 13: A Python program to display a message in the frame.

```python
from tkinter import *

class MyMessage:
    # Constructor
    def __init__(self, root):
        # Create a frame as child to root window
        self.f = Frame(root, height=350, width=500)
        # Let the frame not shrink
        self.f.propagate(0)
        # Attach the frame to root window
        self.f.pack()

        # Create a message widget with some text
        self.m = Message(self.f, text='This is a message that has more than one line of text.',
                         width=200, font=('Roman', 20, 'bold italic'), fg='dark goldenrod')

        # Attach Message to the frame
        self.m.pack(side=LEFT)

# Create root window
root = Tk()

# Create an object to MyMessage class
mb = MyMessage(root)

# The root window handles the mouse click event
root.mainloop()
```

**Output (`Figure 22.20`):**
```text
+-------------------------------------------+

| [Tk] tk                       [_] [□] [X] |
+-------------------------------------------+

|                                           |
|  This is a message                        |
|  that has more than                       |
|  one line of text.                        |
|                                           |
+-------------------------------------------+
```

---

### Program 14: A Python program to create a `Text` widget with a vertical scroll bar attached to it. Also, highlight the first line of the text and display an image in the `Text` widget.

```python
from tkinter import *

class MyText:
    # Constructor
    def __init__(self, root):
        # Create a Text widget with 20 chars width and 10 lines height
        self.t = Text(root, width=20, height=10, font=('Verdana', 14, 'bold'),
                      fg='blue', bg='yellow', wrap=WORD)

        # Insert some text into the Text widget
        self.t.insert(END, 'Text widget\nThis text is inserted into the Text widget.\nThis is second line\nand this is third line\n')

        # Attach Text to the root
        self.t.pack(side=LEFT)


from tkinter import *
class Mycheck:
# Constructor
def init(self, root):
# Create a frame as child to root window
self.f = Frame(root, height=350, width=500)
# Let the frame not shrink
self.f.propagate(0)
# Attach the frame to root window
self.f.pack()
# Create IntVar class variables
self.var1 = IntVar()
self.var2 = IntVar()
self.var3 = IntVar()
# Create check boxes and bind them to display method
self.c1 = Checkbutton(self.f, bg='yellow', fg='green',
font=('Georgia', 20, 'underline'), text='Java',
variable=self.var1, command=self.display)
self.c2 = Checkbutton(self.f, text='Python', variable=self.var2,
command=self.display)
self.c3 = Checkbutton(self.f, text='.NET', variable=self.var3,
command=self.display)
# Attach check boxes to the frame
self.c1.place(x=50, y=100)
self.c2.place(x=200, y=100)
self.c3.place(x=350, y=100)
def display(self):
# Retrieve the control variable values
x = self.var1.get()
y = self.var2.get()
z = self.var3.get()
# String is empty initially
str = ''
# Catch user choice
if x == 1:
str += 'Java '
if y == 1:
str += 'Python '
if z == 1:
str += '.NET'
# Display the user selection as a label
lbl = Label(text=str, fg='blue').place(x=50, y=150, width=200, height=20)

Create root window

root = Tk()

Create an object to Mycheck class

mb = Mycheck(root)

The root window handles the mouse click event

root.mainloop()
```
Output (Figure 22.23):
```text
+-------------------------------------------+
| [Tk] tk                       [_] [□] [X] |
+-------------------------------------------+
|                                           |
|    [✓] Java     [✓] Python     [ ] .NET   |
|                                           |
|    Java Python                            |
|                                           |
+-------------------------------------------+
```

## Chapter 22: Graphical User Interface (GUI) in Python (Programs 17–23)

---

### Program 17: Radio Buttons Selection

```python
import tkinter as tk

class GenderSelector:
    def __init__(self, win):
        self.choice = tk.IntVar()
        tk.Radiobutton(win, text="Male", variable=self.choice, value=1, command=self.show).place(x=40, y=60)
        tk.Radiobutton(win, text="Female", variable=self.choice, value=2, command=self.show).place(x=160, y=60)
        self.status = tk.Label(win, fg="blue")
        self.status.place(x=40, y=110)

    def show(self):
        opt = "Male" if self.choice.get() == 1 else "Female"
        self.status.config(text=f"Selected: {opt}")

app = tk.Tk()
app.geometry("350x200")
GenderSelector(app)
app.mainloop()
```

**Output (`Figure 22.24`):**
```text
+-----------------------------------+

| [Tk] tk               [_] [□] [X] |
+-----------------------------------+

|                                   |
|   ( ) Male        (*) Female      |
|                                   |
|   Selected: Female                |
+-----------------------------------+
```

---

### Program 18: Login Entry Fields

```python
import tkinter as tk

class LoginBox:
    def __init__(self, win):
        tk.Label(win, text="Username:").place(x=30, y=50)
        tk.Label(win, text="Password:").place(x=30, y=90)
        self.user = tk.Entry(win, width=22)
        self.pwd = tk.Entry(win, width=22, show="*")
        self.user.place(x=120, y=50)
        self.pwd.place(x=120, y=90)
        self.pwd.bind("<Return>", self.display)
        self.out = tk.Label(win)
        self.out.place(x=30, y=140)

    def display(self, event):
        self.out.config(text=f"User: {self.user.get()} | Pass: {self.pwd.get()}")

app = tk.Tk()
app.geometry("380x220")
LoginBox(app)
app.mainloop()
```

**Output (`Figure 22.25`):**
```text
+---------------------------------------+

| [Tk] tk                   [_] [□] [X] |
+---------------------------------------+

|  Username:  [ R Nageswara Rao       ] |
|  Password:  [ ******                ] |
|                                       |
|  User: R Nageswara Rao | Pass: ARM123 |
+---------------------------------------+
```

---

### Program 19: Spinbox Controls

```python
import tkinter as tk

class SpinDemo:
    def __init__(self, win):
        self.num = tk.Spinbox(win, from_=5, to=15, width=15)
        self.city = tk.Spinbox(win, values=("Hyderabad", "Delhi", "Kolkata", "Bangalore"), width=15)
        self.num.place(x=40, y=30)
        self.city.place(x=40, y=70)
        tk.Button(win, text="Fetch Values", command=self.show).place(x=40, y=110)
        self.lbl = tk.Label(win)
        self.lbl.place(x=40, y=155)

    def show(self):
        self.lbl.config(text=f"Number: {self.num.get()} | City: {self.city.get()}")

app = tk.Tk()
app.geometry("350x220")
SpinDemo(app)
app.mainloop()
```

**Output (`Figure 22.26`):**
```text
+-----------------------------------+

| [Tk] tk               [_] [□] [X] |
+-----------------------------------+

|  [ 5            |^|v]             |
|  [ Delhi        |^|v]             |
|  +--------------+                 |
|  | Fetch Values |                 |
|  +--------------+                 |
|  Number: 5 | City: Delhi          |
+-----------------------------------+
```

---

### Program 20: Multi-Select Listbox

```python
import tkinter as tk

class UniPicker:
    def __init__(self, win):
        self.lb = tk.Listbox(win, selectmode=tk.MULTIPLE, height=6, width=25)
        for u in ["Stanford", "Oxford", "Texas A&M", "Cambridge", "UC Berkeley"]:
            self.lb.insert(tk.END, u)
        self.lb.place(x=30, y=40)
        self.lb.bind("<<ListboxSelect>>", self.sync)
        self.box = tk.Text(win, width=25, height=6)
        self.box.place(x=230, y=40)

    def sync(self, event):
        items = [self.lb.get(i) for i in self.lb.curselection()]
        self.box.delete("1.0", tk.END)
        self.box.insert("1.0", ", ".join(items))

app = tk.Tk()
app.geometry("460x200")
UniPicker(app)
app.mainloop()
```

**Output (`Figure 22.27`):**
```text
+-----------------------------------------------+

| [Tk] Listbox Demo                 [_] [□] [X] |
+-----------------------------------------------+

|  +-------------------+   +-----------------+  |
|  | [Stanford]        |   | Stanford,       |  |
|  |  Oxford           |   | Cambridge       |  |
|  |  Texas A&M        |   |                 |  |
|  | [Cambridge]       |   |                 |  |
|  |  UC Berkeley      |   |                 |  |
|  +-------------------+   +-----------------+  |
+-----------------------------------------------+
```

---

### Program 21: Application Menu Bar

```python
import tkinter as tk

class AppMenu:
    def __init__(self, win):
        bar = tk.Menu(win)
        win.config(menu=bar)
        f_menu = tk.Menu(bar, tearoff=0)
        for item in ["New", "Open", "Save"]:
            f_menu.add_command(label=item)
        f_menu.add_separator()
        f_menu.add_command(label="Exit", command=win.destroy)
        bar.add_cascade(label="File", menu=f_menu)

        e_menu = tk.Menu(bar, tearoff=0)
        for item in ["Cut", "Copy", "Paste"]:
            e_menu.add_command(label=item)
        bar.add_cascade(label="Edit", menu=e_menu)

app = tk.Tk()
app.geometry("400x220")
AppMenu(app)
app.mainloop()
```

**Output:**
```text
+---------------------------------------+

| [Tk] Menu Example         [_] [□] [X] |
+---------------------------------------+

| File  Edit                            |
+------+--------------------------------+

| New  |                                |
| Open |                                |
| Save |                                |
|------|                                |
| Exit |                                |
+------+--------------------------------+
```

---

### Program 22: File Dialog Open and Save

```python
import tkinter as tk
from tkinter import filedialog

class TextEditor:
    def __init__(self, win):
        self.win = win
        self.txt = tk.Text(win, width=50, height=12)
        self.txt.pack()
        bar = tk.Menu(win)
        win.config(menu=bar)
        fm = tk.Menu(bar, tearoff=0)
        fm.add_command(label="Open", command=self.open_doc)
        fm.add_command(label="Save", command=self.save_doc)
        bar.add_cascade(label="File", menu=fm)

    def open_doc(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, "r") as f:
                self.txt.delete("1.0", tk.END)
                self.txt.insert("1.0", f.read())

    def save_doc(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, "w") as f:
                f.write(self.txt.get("1.0", tk.END))

app = tk.Tk()
TextEditor(app)
app.mainloop()
```

**Output:**
```text
+-----------------------------------------------+

| [Tk] File Dialog Editor           [_] [□] [X] |
+-----------------------------------------------+

| File                                          |
+-----------------------------------------------+

|  Loaded text content appears here...          |
|                                               |
|  +-----------------------------------------+  |
|  | [Select File Dialog: myfile.txt] [Open] |  |
|  +-----------------------------------------+  |
+-----------------------------------------------+
```

---

### Program 23: Data Table Grid (Custom Records)

```python
import tkinter as tk

records = [
    (101, "Santhosh", "Hyderabad", 25000.00),
    (102, "Adhi", "Telangana", 22500.50),
    (103, "Siri", "Ongole", 24000.75),
    (104, "Ashwitha", "Telangana", 26500.00),
    (105, "Sai Charan", "Hyderabad", 23000.25),
    (106, "Nagesh", "Ongole", 21800.00),
    (107, "Sandeep", "Telangana", 27200.50),
    (108, "Sathish", "Hyderabad", 24900.00)
]

app = tk.Tk()
app.title("Employee Records Table")

for r_idx, row in enumerate(records):
    for c_idx, val in enumerate(row):
        cell = tk.Entry(app, width=16, fg="blue", font=("Arial", 11, "bold"))
        cell.grid(row=r_idx, column=c_idx)
        cell.insert(tk.END, val)

app.mainloop()
```

**Output:**
```text
+-------------------------------------------------------------------+

| [Tk] Employee Records Table                           [_] [□] [X] |
+---------------+---------------+---------------+-------------------+

| 101           | Santhosh      | Hyderabad     | 25000.0           |
+---------------+---------------+---------------+-------------------+

| 102           | Adhi          | Telangana     | 22500.5           |
+---------------+---------------+---------------+-------------------+

| 103           | Siri          | Ongole        | 24000.75          |
+---------------+---------------+---------------+-------------------+

| 104           | Ashwitha      | Telangana     | 26500.0           |
+---------------+---------------+---------------+-------------------+

| 105           | Sai Charan    | Hyderabad     | 23000.25          |
+---------------+---------------+---------------+-------------------+

| 106           | Nagesh        | Ongole        | 21800.0           |
+---------------+---------------+---------------+-------------------+

| 107           | Sandeep       | Telangana     | 27200.5           |

+---------------+---------------+---------------+-------------------+
| 108           | Sathish       | Hyderabad     | 24900.0           |
+---------------+---------------+---------------+-------------------+
```
