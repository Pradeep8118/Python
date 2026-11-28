# ============================================================
# PYTHON PRACTICAL EXAM: 15 QUESTIONS
# Topic: str, int, float, bool, set, list, and print()
# Name: __________________________  Date: _______________
# ============================================================
# INSTRUCTIONS:
# 1. Write your Python code directly BELOW each question.
# 2. Use ONLY strings, integers, floats, booleans, sets, lists,
#    variables, simple operations, and print().
# 3. Do NOT use input(), loops, if/else, functions, dictionaries,
#    tuples, or any other topics.
# 4. Do not delete the questions. Complete all 15.
# ============================================================


# QUESTION 1: STRING
# Create a string variable called student_name with your name.
# Print the variable using print().

#Ans - 
student_name = "Pradeep"
print(student_name)
#Output = Pradeep


# QUESTION 2: STRING
# Store your first name and last name in two string variables.
# Print your full name with one space between the names.

#Ans-
first_name = "Pradeep"
last_name =   "Patra"
print(first_name + " " + last_name)
#Output = Pradeep Patra


# QUESTION 3: STRING
# Create a string variable with the value "Python".
# Print its first character and its last character separately.
#Ans-
a = "Python"
print(a[0])
print(a[5])
#Output- P
#        n


# QUESTION 4: INTEGER (int)
# Create two integer variables with values 25 and 15.
# Print their sum.
#Ans -
a = 25
b = 15
print(a + b)
#Output = 40


# QUESTION 5: INTEGER (int)
# Store 12 in one integer variable and 8 in another.
# Print their product and their difference.
#Ans -
a = 12
b = 8
print(a)
print(b)
print(a - b) 
# Output -12
#        8
#        4


# QUESTION 6: INTEGER (int)
# Create an integer variable with value 17.
# Print the result of dividing it by 5 using //.
# Print the remainder using %.

#Ans -
a = 17
b = 5
print(a /b)  
print(a % b)

 #Output = 3.4
 #         2

# QUESTION 7: FLOAT
# Create two float variables with values 12.5 and 7.25.
# Print their sum and their difference.

#Ans- 
a = 12.5
b = 7.25
print(a + b)
print(a - b)

#Output - 19.75
#         5.25

# QUESTION 8: FLOAT
# Store a rectangle's length as 8.5 and width as 4.0.
# Calculate and print its area.
#Ans -
len = 8.5
wid = 4.0
print(len * wid)
#Output = 34.0

# QUESTION 9: BOOLEAN (bool)
# Create one boolean variable with True and another with False.
# Print both variables separately.
#Ans -
a = True
b = False
print(a)
print(b)


# QUESTION 10: BOOLEAN (bool)
# Store 20 and 30 in two integer variables.
# Print the boolean results of these comparisons:
# Is the first number greater than the second?
# Are the two numbers equal?
#Ans -
a = 20
b = 30
c = a >= b
print("c:",c)


# QUESTION 11: LIST
# Create a list containing five integer marks: 70, 80, 90, 85, 95.
# Print the entire list.
#Ans-
list = [70 , 80, 90 , 85, 95]
print(list)



# QUESTION 12: LIST
# Create a list of four fruit names (strings).
# Print the first fruit and the last fruit separately.
#Ans = 
fruits = ["Apple","Mango","Grappes","painaple"]
print("fruits:",fruits)
print(fruits[0])
print(fruits[3])


# QUESTION 13: SET
# Create a set with the integer values 10, 20, 30, and 40.
# Print the set. (The order of set items can vary.)
#Ans-
my_set = [10 , 20 ,30 , 40]
print(my_set)



# QUESTION 14: SET
# Create set_a = {1, 2, 3, 4} and set_b = {3, 4, 5, 6}.
# Print the union of the two sets using |.
# Print the intersection of the two sets using &.
#Ans - 
set_a = {1,2,3,4}
set_b = {3,4,5,6}
set_c = set_a.union(set_b)
set_d = set_a.intersection(set_b)
print("sec_c:",set_c)
print("sec_d:",set_d)


# QUESTION 15: ALL SIX DATA TYPES
# Create SIX variables:
# - a string for a student's name
# - an integer for their age
# - a float for their height
# - a boolean for whether they are enrolled
# - a list of three subject names
# - a set of three unique skill names
# Print all six variables, one per line, using print().
#Ans =
student_name = "Pradeep"
age = 23
height = 5.6
is_enrolled = True
subject_list = ["Java","Python","DataAnalytics"]
unique_skill = ["MERN","Databricks","Snowflake"]
print(student_name)
print(age)
print(height)
print(is_enrolled)
print(subject_list)
print(unique_skill)


# ======================= END OF EXAM ========================
