fruits=["apple", "banana","CHERRY","orange"]

print(fruits)
# print(fruits[0].title()) #title case
# print(fruits[1].upper()) #upper case
# print(fruits[2].lower()) #lower case

# print(fruits[-1]) #negative indexing
# print(fruits[-2]) #negative indexing


fruits[1]= "guava" #changing some values in a  list
print(fruits)

fruits.append("banana") # appending a list
print(fruits)

fruits.insert(1,"tomato") # Insert a new value 
print(fruits)

fruits.pop() # Delete the last item
print(fruits)

fruits.pop(2) # Delete an item from a specific positon
print(fruits)

del fruits[1] # Delete an item from a specific positon
print(fruits)

fruits.remove("apple")
print(fruits)

fruits.append("Peaches")
print(fruits)

fruits.reverse()
print(fruits)

fruits.sort()
print(fruits)