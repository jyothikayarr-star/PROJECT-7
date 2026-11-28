subjects = ["Python", "Maths", "English"]

previous_marks = []
current_marks = []

for subject in subjects:
    mark = int(input("Enter previous marks in " + subject + ": "))
    previous_marks.append(mark)

for subject in subjects:
    mark = int(input("Enter current marks in " + subject + ": "))
    current_marks.append(mark)

for i in range(len(subjects)):
    difference = current_marks[i] - previous_marks[i]

    print("\nSubject:", subjects[i])
    print("Previous Marks:", previous_marks[i])
    print("Current Marks:", current_marks[i])

    if difference > 0:
        print("Improvement:", difference)
    elif difference < 0:
        print("Decline:", abs(difference))
    else:
        print("No change")

total = sum(current_marks)
average = total / len(subjects)

print("\nTotal Marks =", total)
print("Average Marks =", average)