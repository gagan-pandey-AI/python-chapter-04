friends = ["apple" , " orange " , "gagan " , " 555" , " rachit" , "556.45"]
print(friends)

# applying methods of list in list

friends.append("gagan") # append means adding new value in last in list
print(friends)


# Original List
friends = ["apple", "orange", "gagan", "555", "rachit", "556.45"]

# ---------------------------------------------------
# append() -> Adds a single item at the end of the list
friends.append("mango")
print("append():", friends)

# extend() -> Adds multiple items from another list
friends.extend(["banana", "grapes"])
print("extend():", friends)

# insert() -> Inserts an item at a specific position
friends.insert(1, "kiwi")
print("insert():", friends)

# remove() -> Removes the first matching item
friends.remove("555")
print("remove():", friends)

# pop() -> Removes and returns item at given index
removed_item = friends.pop(2)
print("pop():", removed_item)
print("List after pop():", friends)

# index() -> Returns the position of an item
position = friends.index("gagan")
print("index():", position)

# count() -> Counts how many times an item appears
friends.append("apple")
apple_count = friends.count("apple")
print("count():", apple_count)

# sort() -> Sorts the list in ascending order
friends.sort()
print("sort():", friends)

# reverse() -> Reverses the order of the list
friends.reverse()
print("reverse():", friends)

# copy() -> Creates a copy of the list
friends_copy = friends.copy()
print("copy():", friends_copy)

# len() -> Returns the number of items in the list
print("len():", len(friends))

# Accessing list elements using indexing
print("First element:", friends[0])
print("Last element:", friends[-1])

# Slicing -> Extracts a portion of the list
print("Slicing [1:4]:", friends[1:4])

# Checking membership using 'in'
print("'gagan' in list?", "gagan" in friends)

# Updating an element
friends[0] = "watermelon"
print("After updating first element:", friends)

# Deleting an element using del
del friends[1]
print("After del:", friends)

# clear() -> Removes all elements from the list
temp_list = friends.copy()
temp_list.clear()
print("clear():", temp_list)

# ---------------------------------------------------
# Final List
print("Final friends list:", friends)