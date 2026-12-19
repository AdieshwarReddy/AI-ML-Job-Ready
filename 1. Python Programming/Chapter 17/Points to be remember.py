Points to Remember

The data stored on a secondary storage media like hard disk or CD is called a file Once the data is stored in a file, the same data  can be shared by several programs There are two types of files supported by Python : text files and binary les

O Text files store data in the form of text or characters Binary files store data in the form of bytes

The open()method opens a file for some operation itke writing, reading or appending The closed method closes the file

a The read() method reads the file content while writell

method stores data into file For binary files, we have to add 'b' at the end of file open mode For example, wh represents write mode for a binary file

Binary files are useful to handle text files, image files or

audio or video files We need not close the file if we open the file using with statement

Pickle or serialization is the concept of storing objects into a binary file Unpickle or de serialization is the concept of retrieving objects from a binary file.

In pickling, we use dump() method and in unpickling we use loadi) method

In a binary file, to move the file pointer to any position, we can use seekii method

In a binary file to know the position of the file pointer, we can use telli) method

The encode) method converts the string into bytes so that it can be written into a binary file.

2 A binary string can be converted into ordinary string using decode() method

Accessing the contents of a file randomly by moving the file pointer to any byte in the file is called random accessing seek() and relli) methods are used in random accessing of a file.

Random accessing is also possible using mmap (memory mapped filej module.

Zipping and unzipping of files can be done using ZipFile class of zipfile module

The os (operating system) module is useful to perform several operations on directories like finding the currently working directory, changing to a particular directory, renaming or deleting directories and listing the contents of a directory.

The system() method of os module is useful to run commands or executable programs from our Python program.
