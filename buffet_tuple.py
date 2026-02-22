# Buffet Tuple Program

# Create a tuple with foods offered at the restaurant
buffet = ("Pizza", "Pasta", "Salad", "Chicken", "Rice")

# Use a for loop to print each food the restaurant offers
print("Foods the restaurant originally offers:")
for food in buffet:
    print(f"  - {food}")

# Try to modify one of the items (this will cause an error)
print("\nAttempting to modify the tuple...")
try:
    buffet[0] = "Burger"
except TypeError as error:
    print(f"Error: {error}")
    print("Tuples are immutable and cannot be modified directly.")

# The restaurant changes its menu, replacing two items with different foods
print("\nThe restaurant has changed its menu.")
buffet = ("Pizza", "Steak", "Salad", "Fish", "Rice")

# Use a for loop to print each item on the revised menu
print("\nFoods on the revised menu:")
for food in buffet:
    print(f"  - {food}")
