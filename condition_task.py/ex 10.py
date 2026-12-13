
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


