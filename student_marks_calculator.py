subject = []
marks = []
n = int(input("enter the number of subjects :- "))
for i in range(n):
    sub = input(f"enter the name of subject {i+1} :- ")
    mark = int(input(f"enter the marks of subject {i+1} :- "))
    subject.append(sub)
    marks.append(mark)
    total = sum(marks)
    percentage = (total/(n*100))*100
    if percentage >= 90:
        grade = "A+"
    elif  percentage <90 and percentage >= 80:
        grade = "A"
    elif  percentage < 80 and percentage >= 70:
        grade = "B" 
    elif percentage < 70 and percentage >= 60:
        grade = "C"
    elif percentage < 60 and percentage >= 30:
        grade = "D"
    else:
        grade = "F"
print("-----RESULT-----")
print(f"total marks :- {total}")
print(f"percentage :- {percentage:.2f}%")
print(f"grade :- {grade}")
