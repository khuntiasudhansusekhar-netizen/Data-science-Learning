# print("Hellow \n world!")
# print("this is tab\t character.")
''' syntax of lambada function is : lambda arguments : expression'''
'''lambda = create a lambda function
    arguments = input values(like function parameters)
     expression= single line operation'''
#single value
squre = lambda x: x*x
print(squre(5))
add = lambda x,y:x+y
print(add(3,4))
students = [("Ram", 80), ("Hari", 60), ("Sam", 90)]

sorted_students = sorted(students,key=lambda x: x[1] )
print(sorted_students)