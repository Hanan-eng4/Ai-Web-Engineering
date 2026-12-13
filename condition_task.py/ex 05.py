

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
    
    