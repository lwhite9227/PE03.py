# Animal List Program

# Create a list with at least seven animals
animals = ["Lion", "Tiger", "Elephant", "Giraffe", "Zebra", "Penguin", "Dolphin", "Panda"]

# Use a for loop to print out the name of each animal
print("All animals in the list:")
for animal in animals:
    print(f"  - {animal}")

# Print the first three items in the list
print("\nThe first three items in the list are:")
print(animals[:3])

# Print three items from the middle of the list
print("\nThree items from the middle of the list are:")
print(animals[2:5])

# Print the last three items in the list
print("\nThe last three items in the list are:")
print(animals[-3:])
