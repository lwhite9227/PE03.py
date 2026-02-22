# Dinner Invite List Program

# Create a list with at least three people
guests = ["Ana", "Kelly", "Porshia"]
print("Original guest list:")
print(guests)

# Modify the list by replacing one guest who can't make it
print("\nReplacing one guest...")
guests[1] = "Noble"  # Ana can't make it, inviting Noble instead
print("Updated guest list:")
print(guests)

# Use insert() to add a guest at the beginning
print("\nAdding a guest at the beginning...")
guests.insert(0, "Kelly")
print(guests)

# Use insert() to add a guest in the middle
print("\nAdding a guest in the middle...")
guests.insert(2, "Frances")
print(guests)

# Use append() to add a guest at the end
print("\nAdding a guest at the end...")
guests.append("Jake")
print(guests)

# Use pop() to remove guests until only two remain
print("\nRemoving guests from the list:")
while len(guests) > 2:
    removed_guest = guests.pop()
    print(f"Sorry {removed_guest}, I can't invite you to dinner.")

print(f"\nFinal guest list: {guests}")
