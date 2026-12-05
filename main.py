Requirements:
# Create a Python program using Nested If.
# 1.    Ask customer name.
# 2.    Ask electricity units consumed.
# 3.    If units are less than or equal to 100:
#     If units are greater than 0, print Low Usage.
#    Otherwise print Invalid Units.
# 4.    If units are greater than 100:
#    Print High Usage.
customer_name = input("Enter customer name: ")
electricity = int(input("Enter electricity consumption: "))

if electricity <= 100:
    if electricity > 0:
        print(customer_name, "Low Usage")
    else:
        print("Invalid Units")
else:
    print(customer_name, "High Usage")



# Ask student name.
# Ask student marks.
# If marks are greater than or equal to 35:
# - If marks are greater than or equal to 75 → Print Distinction
# - Otherwise → Print Pass
# Otherwise → Print Fail

student_name=input("Enter your name: ")
student_marks=int(input("Enter your marks: "))
if student_marks>=35:
    if student_marks>=75:
        print('distinction')
    else:
        print('pass')
else:
    print('fail')