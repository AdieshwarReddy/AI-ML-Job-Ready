Points to Remember

2 The datetime class handles a combination of date and time

The date class handles dates of Gregorian calendar, without taking time sone into consideration.

3. The time class handles time assuming that every day has exactly 24 X 60 X 60 seconds

The tumedelta class is useful to handle the durations. The duration may be the difference between two date, time, or datetime instances.

The number of seconds elapsed since the epoch can be determined using time() function of 'time' module.

To get date and time from the epoch seconds, we can use localtime() and ctime() functions of 'time' module.

To know the current date and time, we can use ctime() function of 'time' module.

To know the current date and time, we can take the help of now() method of 'datetime' class that belongs to 'datetime' module.

The today() method of datetime class returns the current date and time. Similarly today() method of date class returns only the current date.

The combine() method is useful to combine date and time and returns datetime class object

The replace() method is useful to change the contents of datetime class object.

The contents of the datetime, date and time classes objects can be formatted using strftime() method. This method contains several format codes to format the date and

time values

The divmod() method returns the quotient and remainder of division. It is used as quotient, remainder divmodja, b) # quotient a//b and remainder- a%b

The timedelta class of 'datetime' module is useful to find the durations like difference between two dates or finding the date after adding a period to an existing date.

To stop execution of a program temporarily for a given amount of time, we can use sleep() function of time' module.

To generate a range of random numbers, we can use randrange() function of "random" module

Python provides two functions: perf counter() and process time() of 'time' module to measure the time difference between two points in a program.

The perf counterii function is useful to return the time taken by the program to execute a group of statements including the sleeping time of the process.

The process time() function measures the total time taken by the program and CPU in executing a group of statements excluding the sleeping time of the process.

The isleap() function of calendar module is useful for testing whether a year is leap or not.

The monthly, m) function of calendar' module is useful to display a month's calendar.

The calendar(year) function of 'calendar' module is useful to display a year's calendar.
