Points to Remember

A class is a model or plan to create objects. The objects of a class are also called

instances.

A class contains attributes which are nothing but variables.

A class can contain methods which are useful to process variables.

A method is a function that is written inside a class.

The object class is the base class from where all other classes are derived.

To use a class, generally we should create an instance. To create an instance of a

class, we can write:

instancename Classname()

A constructor is a special method that is useful to declare and initialize the instance variables. The general format of the constructor is:
definit (self, parameters):


A constructor is called only once at the time of creating an instance or object.

'self is a variable that contains by default the memory address of the instance. We need not pass anything to this variable.

The 'self variable becomes the first parameter for constructor and instance methods

Q Instance variables are the variables whose separate copy is created in every instaticx (or object). Instance variables are referenced as instancename.var.

Class variables are the variables whose single copy is available to all the instances of the class. Class variables are also called static variables. Class variables referenced as classname.var.

A namespace represents a memory block where names are mapped (or linkedi objects. A class will have class namespace and an instance will have its ow namespace called instance namespace.

The variables in the class namespace are referenced as classname.var. The variables in the instance namespace are referenced as instancename.var.

Instance methods are the methods which act upon the instance variables of the class Instance methods are bound to instances for objects) and hence called at instancename.method().

Instance methods use 'self' as first default parameter.

Instance methods are again classified as accessor methods and mutator methods Accessor methods access or read the instance variables; whereas, mutator methods not only read the instance variables but also modify them.

Generally, accessor methods are written in the form of getXXX() and hence they are also called getter methods. Mutator methods are written in the form of setXXXI) and hence are called setter methods.

Class methods are the methods which act on the class variables or static variables These methods are written using @classmethod decorator above them. These methods are generally called using the classname.method().

Class methods are written using 'cls' as their first parameter.

Static methods are used when some processing is related to the class but does no need the class or its instances to perform any work. Static methods are written with decorator @staticmethod above them. Static methods are called in the form classname.method().

It is possible to create inner classes within a class. To refer to the inner cia members, we can create inner class object as: innerobj Outerclass().Innerclass() innerobj = outerobj.innerobj
