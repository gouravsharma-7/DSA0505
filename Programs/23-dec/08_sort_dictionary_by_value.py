marks = {"Ravi": 75, "Priya": 92, "Arun": 68}

sorted_marks = dict(sorted(marks.items(), key=lambda item: item[1]))

print(sorted_marks)
