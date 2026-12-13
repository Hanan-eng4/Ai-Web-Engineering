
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


