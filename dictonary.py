student_marks={'sita':95,'aakash':80,'anvesh':56,'honey':41,'mallesh':15,'arjun':54,'mani':29}
student_grade={}
for i in student_marks:
    marks=student_marks[i]
    if marks>90:
        student_grade[i]='A+'
    elif marks>80:
        student_grade[i]='A'
    elif marks>70:
        student_grade[i]='B+'
    elif marks>60:
        student_grade[i]='B'
    elif marks>50:
        student_grade[i]='C+'
    elif marks>40:
        student_grade[i]='C'
    else:
        student_grade[i]='D'
print(student_grade)
