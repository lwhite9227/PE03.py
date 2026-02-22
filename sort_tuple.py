


tuples_list = [('452', 10), ('256', 5), ('100', 20), ('135', 15)]

print("Input list of tuples:")
print(tuples_list)


sorted_list = sorted(tuples_list, key=lambda x: x[1])

print("\nTuples sorted by the second item (Method 1 - using sorted()):")
print(sorted_list)


tuples_list_copy = tuples_list.copy()
tuples_list_copy.sort(key=lambda x: x[1])

print("\nTuples sorted by the second item (Method 2 - using sort()):")
print(tuples_list_copy)


from operator import itemgetter

sorted_list_method3 = sorted(tuples_list, key=itemgetter(1))

print("\nTuples sorted by the second item (Method 3 - using itemgetter()):")
print(sorted_list_method3)
