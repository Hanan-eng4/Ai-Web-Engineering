# # Part A:   Creating strings


# # Task 1: Quotes

print("Quetta")
print('Quetta')

print("It's a sunny day in Lahore")

print('Our teacher said "Well done"')



# # Task 2: Variables and multiline strings

city = "Bahawalpur"
print(city)

address = """House 12, Street 5 
Model Town
Bahawalpur"""
print(address)




# # Part B: Indexing, looping, length and checking

# # Task 3: Indexing

word = "Pakistan"
print(word[0])
print(word[3])
print(word[-1])


# # Task 5: Length

print(len("Islamabad"))

print(len("Minar e Pakistan"))        # in indexing we also count the space


# Task 6:  in and not in

sentence = "Python is easy and fun"
print("easy"in sentence)

print("hard" not in sentence)


if 'fun' in sentence:
    print("Yes,'fun' is present.")
    

if 'boring' not in sentence:
    print("No,'boring' is NOT present.")
    
    
    
    
    
# Part C: Slicing

# Task 7: Slice a city name 

city = "Faisalabad"
print(city[0:6])
print(city[:3])
print(city[6:])
print(city[-4:-1])
print(city[-1])

# Task 8: Slicing a phone number

phone = "0300-1234567"

print(phone[0:4])
print(phone[5:])
print(phone[-3:])






# Part D: Modify Strings 

# Task 9: upper(), lower() and strip()

s = " welcome to python class "

print(s.strip())
print(s.strip().upper())

print("PYTHON IS FUN".lower())


# Task 10:replace()

line = "I live in Lahore"
print(line.replace("Lahore","Karachi"))
print(line)            # Strings in Python are immutable, so .replace()    returns a new string instead of modifying the original variable.



# Task 11: Split()

name = "Ali,Sara,Hamza" 
print(name.split(","))

town = "Lahore-Multan-Quetta"
print(town.split("-"))



# Part E: Concatenation and f-strings

# Task 12: Join strings with +

first = "Ayesha"
last = "khan"
print(first+last)

# with space
first = "Ayesha"
last = "khan"
print(first+" "+last)

print("Welcome, "+ first+" "+last+ "!")



# Task 13: Fix the error

# age = 20
# print("Ayesha is "+ age)           #TypeError: can only concatenate str (not "int") to str


# with f-string
age = 20
print(f"Ayesha is {age} years old.")


# Task 14: Shop bill with f-strings
price = 250
qty = 3
print(f"price: {price:.2f} PKR")
print(f"Total for {qty} items: {price*qty} PKR")




# Part F: Escape characters

# Task 15: Five escape characters

print("She said \"Pakistan Zindabad\"")  # Used \" to escape double quotes inside a double-quoted string

print('It\'s a holiday today')           # Used \' to escape the single quote inside a single-quoted string

print("C:\\Users\\Ali")                  # Used \\ to print literal backslashes

print("Lahore\nKarachi")                 # Used \n to insert a new line

print("Name\tSara")                      # Used \t to insert a tab space






# Part G: String methods

# Task 16: title() and capitalize()

a = "minar e pakistan"
print(a.title())

b = "quetta"
print(b.capitalize())

c = "ISLAMABAD"
print(c.lower().capitalize())



#Task 17: count() and find()

text = "banana bread"
print(text.count("a"))
print(text.find("bread"))
print(text.find("cake"))



# Task 18: startswith(), endswith(), isdigit() and isalpha()

print("Bahawalpur".startswith("Baha"))
print("Bahawalpur".endswith("pur"))
print("2026".isdigit())
print("20 26".isdigit())      # bcz space is not a digit
print("Lahore".isalpha())
print("Lahore2026".isalpha())



# Task 19: join()

city = ["Lahore", "Multan", "Quetta"]
print("-".join(city))

city1 =["Pakistan", "Zindabad"]
print(" ".join(city1))




# Bonus challenge: Clean an email address

# Task 20

email = " Hamza.Ali@Gmail.com " 

clean = (email.strip().lower())
print(clean)

print("@" in clean)
print(clean.endswith(".com"))

at = clean.find("@")
print(at)

username = clean[:at]
print(username)


print(f"username: {username}")