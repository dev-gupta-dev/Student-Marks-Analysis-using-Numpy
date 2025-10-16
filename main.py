import numpy as np

marks = np.array([
    [85, 90, 78],   # Student 1
    [88, 76, 92],   # Student 2
    [75, 80, 85],   # Student 3
    [90, 95, 89],   # Student 4
    [70, 65, 60]    # Student 5
])

print("Original Marks (Students x Subjects):\n", marks)

total_marks = np.sum(marks, axis=1)   # total marks of each student
average_marks = np.mean(marks, axis=1) # average marks per student
highest_marks = np.max(marks)         # overall highest
lowest_marks = np.min(marks)          # overall lowest

print("\nTotal Marks of Students:", total_marks)
print("Average Marks of Students:", average_marks)
print("Highest Marks Overall:", highest_marks)
print("Lowest Marks Overall:", lowest_marks)

reshaped = marks.reshape(3, 5)   # reshape into 3 rows, 5 columns
print("\nReshaped Marks (3x5 Matrix):\n", reshaped)
