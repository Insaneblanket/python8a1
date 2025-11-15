marks = (1,2,3,4,5)
print(marks)

marks = ("Welcome", 45, False)
print(marks)

#nested tuples
marks = (66, [23,45,56,76],(2,5,8,2))
print(marks)

marks = ('p','r','t','y')
print(marks[2])

marks2 = (66, [23,45,56,76],(2,5,8,2))
print(marks2[1][3])

slice = marks[0:3]
print(marks)

for i in marks:
    print("It is ", i)