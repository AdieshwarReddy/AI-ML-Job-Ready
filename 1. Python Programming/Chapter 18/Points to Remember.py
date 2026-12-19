Points to Remember

A regular expression is a string that contains special symbols and characters to find and extract the information needed by us from the given data.

a Generally, we should use raw strings that start with 'r' in creation of regular expressions. We can also use normal strings but they are not advisable as they retain the meaning of escape characters.

The matchi) method searches in the beginning of the string and returns result in an object.

The search method searches the string from beginning till the end and returns the first occurrence of the matching string in an object

The findall() method searches the string from beginning till the end and returns all occurrences of the matching string in the form of a list object.

The split() method splits the string according to the regular expression and the resultant pieces are returned as a list.

The sub() method substitutes new strings in the place of existing strings in the main string.


Ad represents any numeric digit from 0 to 9.

D represents any non-numeric digit.

as represents white space like \t, \n, \r, \for \v.

S represents a character that is not white space.

w represents any alphanumeric character, i.e. A to Z a to z, 0 to 9

W represents any non-alphanumeric character.

A matches only at start of the string.

Z matches only at end of the string.

+ indicates 1 or more repetitions.

indicates 0 or more repetitions.

? indicates 0 or 1 repetitions of the preceding expression

(m) indicates exactly m occurrences.

(m,n) indicates from m to n.

$matches any character except new line.

matches beginning of a string.

$matches ending of a string.

... denotes a set of possible characters.

[^...) matches every character except the ones inside brackets.

(...) matches the regular expression inside the parentheses and the result can be captured.

R|S matches either R or S.

It is possible to use regular expressions on files including HTML files.
