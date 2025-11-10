my_list = [] # creates an empty list
#print(my_list) # prints the empty list
# adds new values to the end of the list 
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# changes the value of the second element in the list
my_list[1] = 15

#creates a new list
second_list = [50, 60, 70]

#joins two lists together and saves in the first list
my_list.extend(second_list)

#removes the last elememnt from the list
del my_list[-1]

index = my_list.index(30)

print("The index of 30 is:")
print(index)


print("Updated list:")
print(my_list)
