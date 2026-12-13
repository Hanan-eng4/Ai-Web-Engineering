 # Exercise 3: Pass or fail
  # Take a student’s marks out of 100. 40 or above is Pass; below 40 is Fail.
 

marks = float(input("enter the marks: "))

if marks >= 40  and marks <= 100:
    print("pass")
elif marks > 0 and marks < 40 : 
    print("fail")
else:
    print("invalid")
    
    