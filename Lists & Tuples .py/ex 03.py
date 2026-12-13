# Exercise 3: 
# Shopping list Start with ["bread", "milk", "eggs"].
# Then: ● append "rice" ● insert "sugar" at index 1 ● remove "milk" ● pop() the last item and print what was popped Expected: popped rice, final list ['bread', 'sugar', 'eggs'] 

Shoppinglist =  ["bread", "milk", "eggs"]

Shoppinglist.append("rice")
Shoppinglist.insert(1,"sugar")
Shoppinglist.remove("milk")
popped_item = Shoppinglist.pop()

print(f"popped {popped_item}, finallist{Shoppinglist}")
