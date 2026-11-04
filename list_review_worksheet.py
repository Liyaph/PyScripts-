# create a one dimensional list
# initialize the list with size
lst = [0] * 10

# add new element
lst.append(69)
print(f"list of elements:{lst}")
len(lst)

lst[0] = 24
print(lst)

# use random numbers to generate list
import random
for i in range(len(lst)):
    lst[i] = random.randint(1,100)
print(f"random list elements: {lst}")

# append data
for i in range(10):
    lst.append(random.randint(1,100))
print(f"list of elements with appended data: {lst}")
# we added onto lst with 10 more randomm numbers

# the difference using append or extend
lst1 = [1,2,3]
lst.append(lst1) # append adds another list within lst
print(f"list of elements: {lst}")

#extend merges original with lst1
lst.extend(lst1)
print(f"lst extended with lst1: {lst} ")

# list comprehension - generate 5 random numbers in a list
new_list = [random.randint(1,100) for _ in range(5)]
print(f"new list elements with 5 random numbers between 1 and 100: {new_list}")

# print list using FOR loop
for i in range(len(new_list)):
    print(f"{new_list[i]}", end=" ")
print()

# print list using collection way of loop
for num in new_list:
    print(num,end=" ")
print()

# sort a list
sorted_list = sorted(new_list)
print(f"Sorted list:{sorted_list}")
print(f"The max value of one-dim list:{max(new_list)}")
print(f"The sum of one-dim list:{sum(new_list)}")
print(f"The min value of one-dim list:{min(new_list)}")

#  generate a two-dimensional list using list comprehension
two_dim = [[random.randint(1,100) for _ in range(5)] for _ in range(3)]
print(f"two-dim list:{two_dim}")

#  locate the max value of each row in two_dim list
max_rows =[max(row) for row in two_dim]
print(f"Max value in each row:{max_rows}")

# locate the max value in two_dim list
max_value = max(max_rows)
print(max_value)

# get min value of each row
min_rows =[min(row) for row in two_dim]
print(f"Min value in each row:{min_rows}")

# get min value of the two_dim list
min_value = min(min_rows)
print(f"minimum value of 2-D list: {min_value}")

# locate the max value for each column
# *two_dim is to unpack the two_dim list into multiple rows
# zip method is to group column into a tuple
max_cols = [max(col) for col in zip(*two_dim)]
print(f"Max value in each col:{max_cols}")

###########################################################
# create an empty dictionary
d = {}

# create a dictionary with fixed value
d = {'one':1,'two':2,'three':3}

# dictionary key cannot be duplicated
# re-assign value for key 'three'
d['three'] = 5
print(f"dictionary:{d}")

# traverse the dictionary with key and vaalue
for k,v in d.items():
    print(f"Key:{k} Value:{v}")

# add a new dictionary with reversed key and value pair
d2 = {}
for k,v in d.items():
    d2[v] = k
print(d2)