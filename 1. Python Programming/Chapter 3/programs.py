Program 1: A Python program to display the sum of two complex numbers.

#python program to add two complex numbers

c1= 2.5+2.53

c2 3.0-0.53

c3 = c1 + c2
 
print("Sum=", c3)

Output:

C:\>python_add.py Sum= (5.5+2j)


Program

Program 2: A program to convert numbers from octal, binary and hexadecimal systems into decimal number system.

n1 = 0017

# python program to convert into decimal number system

n2 0B1110010

n3 = 0x1c2

n=int(nl)

print('Octal 17 = ', n)

n = int(n2)

print('Binary 1110010 = ', n) n = int(n3)

print('Hexadecimal 1c2 = ', n)

Output:

C:\>python convert.py Octal 17 15

Hexadecimal 1c2 = 450

Binary 1110010 = 114


Program 3: In this program, we are going to rewrite Program 2 using int() function to convert numbers from different number systems into decimal number system.

python program to convert into decimal number system v2.0

$1 "17"" 52- "1110010" 53 = "1c2"

n=int(s1, 8), print('Octal 17', n) nint(s2, 2) print('Binary 1110010', n) nint(s3, 16) print('Hexadecimal 1c2', n)

Output

C:\>python convert.py Octal 17 15 Binary 1110010 = 114 Hexadecimal 1c2 = 450


Program 4: A Python program to create a byte type array, read and display the elements of the array.

# program to understand bytes type array

# create a list of byte numbers elements = [10, 20, 0, 40, 15]

#convert the list into bytes type array x = bytes (elements)
# retrieve elements from x using for loop and display

for i in x: print(i)

Output:

C:\>python bytes.py

10

20

0

40

15
