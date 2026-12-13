# Leap Year Checker
# Problem: Determine if a year is a leap year. (Leap years are divisible by 4, but not by 100 unless also divisible by 400).

year = int(input("enter the year: "))

if year % 400 == 0 :
    print("leap year")
elif year % 100 == 0 :
    print("not a leap year")
elif year % 4 == 0 :
    print("leap year")
else:
    print("not a leap year")