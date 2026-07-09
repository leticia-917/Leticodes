num = [1,2,3,4,5,6,"9"]

num[5] = 100
num

# This will add 100 to the last location in a list
num.append(100)

# This is to remove a value from a list using the index value
num.pop(5)

# This is to remove the value '9' from a list
num.remove('9')

# This is to count the total number of a value in a list
print(num.count(100))

# This is to add a value to the list by providing the index value and value to be added
num.insert(6,150)

# This is to extend a list
num.extend([5,6,8,9,0,7,100])

names = ["daniel","femi"]

added = names + num
print(added)
# this is a single line comment

""" THIS IS A MULTILINE COMMENT """
#when a variable is written in capital letter eg FRUITS,it represents a VIP
