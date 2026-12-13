# Password Strength Checker
# Problem: Check if a password is "Weak", "Medium", or "Strong". Criteria: < 6 chars (Weak), 6-10 chars (Medium), >10 chars (Strong).

password = input("enter the password: ")

length = len("password")

if length < 6:
    print("Weak")
elif length <= 10:
    print("medium")
else:
    print("strong")