# Exercise 1: Positive, negative or zero

# Take a number and print whether it is Positive, Negative or Zero.



number = float(input("enter the number: "))

if number > 0:
    print("positive")
elif number < 0 :
    print("negative")
else:
    print("zero")
    
    
    
# Exercise 2: Voting eligibility
# Take a person’s age. At 18 or above, print “Eligible to vote”. Otherwise, print how many
# years are left.


age = int(input("enter the age: "))

if age > 18:
    print("Eligible to vote")
else:
    years_left = 18 - age
    print(f"you can vote in {years_left} years.")
    
    
    
 # Exercise 3: Pass or fail
 # Take a student’s marks out of 100. 40 or above is Pass; below 40 is Fail.


marks = float(input("enter the marks: "))

if marks >= 40  and marks <= 100:
    print("pass")
elif marks > 0 and marks < 40 : 
    print("fail")
else:
    print("invalid")
    
    
    
    
# Exercise 4: Divisible by 5 and 11
# Check whether a number is divisible by both 5 and 11. Use % and and

num = int(input("enter the number: "))

if num % 5 == 0 and num % 11 == 0:
    print("divisible by both 5 and 11")
else: 
    print("not divisible by 5 and 11")
    
    


# Exercise 5: Weather advice
# Take the temperature in °C and print the advice

temp = float(input("temperature in °C: "))

if temp < 10 :
    print("cool and wear jacket")
elif temp <= 25:
    print("Pleasant")
elif temp <= 35:
    print("Warm")
else:
    print("Very hot, stay hydrated")
    
    
    

# Exercise 6: Day name
# Take a number from 1 to 7 and print the day (1 = Monday … 7 = Sunday). Any other number
# prints “Invalid day”.


day = int(input("Enter a number: "))

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid day")





# Exercise 7: Shop discount
# Take the bill amount and print the discount and the final amount.


bill = float(input("enter the bill amount: "))


if bill >= 5000:
    discount = bill * 10/ 100
elif bill >= 2000:
    discount = bill * 5/ 100
else:
    discount = 0
    
finalamount = bill - discount

print("discount", discount)
print("finalamount", finalamount)





# Exercise 8: Character type
# Take one character and print whether it is a Vowel, Consonant, Digit or Special character.
# Hint: .isdigit(), .isalpha(), and .lower() in "aeiou".


ch = input("Enter a single character: ")

if ch.isdigit():
    print("Digit")
elif ch.isalpha():
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Special character")




# Exercise 9: Triangle checker
# Take three sides. If any two sides add up to no more than the third, print “Not a valid
# triangle”. Otherwise print its type: Equilateral (all equal), Isosceles (two equal) or Scalene
# (none equal).



a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if a + b <= c or a + c <= b or b + c <= a:
    print("Not a valid triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")




# Exercise 10: Mobile package
# Take the balance and the package price. If the balance is enough, print “Package
# activated” and the remaining balance. Otherwise, print how much more is needed.

balance = float(input("Enter your current balance: "))
price = float(input("Enter the package price: "))

if balance >= price:
    remaining = balance - price
    print("Package activated")
    print("Remaining balance:", remaining)
else:
    needed = price - balance
    print("Insufficient balance! You need", needed, "more.")





# Exercise 11: University admission
# A student is eligible if (Matric 60% or above and Inter 50% or above), or Entry test 70 or
# above. Take all three and print Eligible or Not eligible.


matric = float(input("Enter Matric: "))
inter = float(input("Enter Inter: "))
entry_test = float(input("Enter Entry test marks: "))

if matric >= 60 and inter >= 50:
    print("Eligible")
elif entry_test >= 70:
    print("Eligible")
else:
    print("Not eligible")






# Exercise 12: Ride fare calculator
# Fare = Rs 100 base + Rs 40 per km. At night (hour 22 or later, or before 6), add 20%. Take
# the km and the hour (0–23) and print the final fare.


km = float(input("Enter distance in km: "))
hour = int(input("Enter the hour: "))

fare = 100 + (40 * km)


if hour >= 22 or hour < 6:
    fare = fare * 1.20  

print(f"Final fare: Rs {fare}")
