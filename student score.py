import matplotlib.pyplot as plt

student_names = ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Heidi', 'Ivan', 'Judy']
student_scores = [85, 92, 78, 90, 88, 95, 80, 91, 87, 89]

marks_perc = []
for x in student_scores:
    res = (x/100)*100
    marks_perc.append(res)

print(marks_perc)


def marks_line_chart():
    plt.plot(student_names, student_scores)
    plt.title("students Marks Graph")
    plt.xlabel("Students Names")   
    plt.ylabel("Student Marks")
    plt.show()

marks_line_chart()


def marks_line_chart():
    plt.plot(student_names, student_scores)
    plt.title("students Marks Graph")
    plt.xlabel("Students Names")   
    plt.ylabel("Student Marks")
    plt.show()