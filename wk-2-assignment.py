# creating an empty list
my_list =[]

# appending elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# inserting 15 at position 2
my_list.insert(2, 15)

second_list = [50, 60, 70]

# extending the list with another list
my_list.extend(second_list)

# removing the last element
my_list.pop(-1)

# sorting my_list in ascending order
my_list.sort()

# finding and printing the index of 30
print(my_list.index(30))