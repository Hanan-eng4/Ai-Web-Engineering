# Part A: Comments and variables
#Task 1  Three types of Comments

#one line comment

#hi how are u

# Multiline comment

"""
hi how can i help u
hi how are u
"""

#hi how can i help u
#hi how are u




# Task 2

#Create and print variables.
Name = "Ali"
Age = 21
City = "Multan"
Cgpa = 3.45
print(Name,Age,City,Cgpa)

print(Name +'is From' +City)


# Task 3 
x,y,z= "Lahore","Karachi","Quetta"
print(x,y,z)

a=b=c = 0
print(a,b,c)

cities = ["Peshawar","Multan","Sialkot"]
d,f,g = cities
print(d,f,g)



# Task 4

# 2nd_place       this is invalid becase variable numbers cannot start   with numbers 
#  my-name     this is invalid bcz variable names dont contain(-)
#  Class        this is valis bcz "Class" bzc in this C is upper later if we have class with(all lower leter ) then they invalid bcz they reserved in python
# _total        this is valid bcz  (_)   exists in variable name
#  studentname  this is valid camelcase with no space
# total marks    invalid bcz space not allowed in variable name



# Task 5     

marks = 85
Marks = "eighty five"
print(marks,Marks)

value = 10
print(type(value))

value = "ten"
print(type(value))



# Task 6

# camel case
firstname = "Sara"
print(firstname)

# Pascal Case        (mostly uses)
FirstName = "Sara"
print(FirstName)

# snake_case 
first_name = "Sara"
print(first_name)



# Task 7
x = 1
print(type(x))

y = 2.8
print(type(y))

z = 1j
print(type(z))



# Task 8

n1 = 35656222554887711
print(n1,type(n1))

n2 =  -3255522
print(n2,type(n2))

n3 = 35e3
print(n3,type(n3))

n4 =  12E4
print(n4,type(n4))

n5 = -87.7e100
print(n5,type(n5))






# task 9 
a = 17
b = 5

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)




# Task 10

x = -7.65

print(abs(x))
print(round(x,1))
print(round(x))
print(pow(2,10))
print(divmod(125,60))




# Task 11

z = 3+5j
print(z.real)
print(z.imag)



# Task 12

import random
# smallest number = 1    ,   Largest number = 9
print(random.randrange(1,10))
print(random.randrange(1,10))
print(random.randrange(1,10))




# Task 13 

x = 1
y = 2.8

print(float(x))
print(int(y))
print(complex(x))



# Task 14 
print(int(1))
print(int(2.8))
print(int("3"))
print(float(1))
print(float("3"))
print(float("4.2"))
print(str(2))
print(str(3.0))




# Task 15 

print("45" + "55")
print( int("45") + int("55"))

age = 21
print("Ali is " + str(age) + " years old")
# Without str(), Python raises a TypeError because it cannot concatenate (join) a string and an integer directly using the + operator.



# Task 16

price = "1250.50"
qty = "3"

# convert text into numeric types
subtotal = float(price) * int(qty)

# add 10% service charge
total = subtotal * 1.10

print("subtotal", subtotal)
print("total", round(total,2))
print("Rounded", round(total))


