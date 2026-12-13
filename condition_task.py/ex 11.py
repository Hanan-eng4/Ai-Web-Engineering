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
