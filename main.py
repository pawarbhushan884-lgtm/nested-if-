student_name=input("Enter your name: ")
student_marks=int(input("Enter your marks: "))
if student_marks>=35:
    if student_marks>=75:
        print('distinction')
    else:
        print('pass')
else:
    print('fail')