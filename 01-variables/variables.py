print ("Hello world!")
#In Python, variables are created when you assign a value to it:
a = 4;

# in python we use : instead of {} for loops, conditions such as for, if, while
# and also we do not need () to specify the condition of the if statement :D
if(3<a):
    print("3 is less than ", a); print("yey")
else:
    print(" 3 is greater than ", a)

# c is another reference to b which means they are
b =[1,2,3]
c = b
print (b)
print (c)

b.append(4)
print (b)
print (c)

# runtime objects (values) vs. variables

import sys
print(sys.version)

print(" This is in the first line", end="")
print(" This is actually in the second line")

