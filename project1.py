import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("==========================================")
print(" STUDENT PERFORMANCE & ATTENDANCE ANALYTICS")
print("==========================================")

n = int(input("\nEnter number of students (minimum 100): "))

while n < 100:
    print("Please enter at least 100 students.")
    n = int(input("Enter number of students: "))

data = []

for i in range(n):

    print("\n--------------------------------")
    print("Enter Details of Student", i + 1)
    print("--------------------------------")

    student_id = 101 + i

    name = input("Enter Student Name: ")
    gender = input("Enter Gender (Male/Female): ")
    course = input("Enter Course (CSE/AIML/ECE): ")
    subject = input("Enter Subject: ")

    attendance = float(input("Enter Attendance (0-100): "))

    while attendance < 0 or attendance > 100:
        print("Attendance must be between 0 and 100.")
        attendance = float(input("Enter Attendance: "))

    assignment = float(input("Enter Assignment Marks (0-20): "))

    while assignment < 0 or assignment > 20:
        print("Enter marks between 0 and 20.")
        assignment = float(input("Enter Assignment Marks: "))

    midterm = float(input("Enter Midterm Marks (0-30): "))

    while midterm < 0 or midterm > 30:
        print("Enter marks between 0 and 30.")
        midterm = float(input("Enter Midterm Marks: "))

    final = float(input("Enter Final Marks (0-50): "))

    while final < 0 or final > 50:
        print("Enter marks between 0 and 50.")
        final = float(input("Enter Final Marks: "))

    total = assignment + midterm + final

    if total >= 40:
        result = "Pass"
    else:
        result = "Fail"

    student = {
        "Student_ID": student_id,
        "Name": name,
        "Gender": gender,
        "Course": course,
        "Subject": subject,
        "Attendance": attendance,
        "Assignment_Score": assignment,
        "Midterm": midterm,
        "Final": final,
        "Total": total,
        "Result": result
    }

    data.append(student)

print("\nAll student data collected successfully!")

df = pd.DataFrame(data)

print("\nSTUDENT DATA")
print(df.to_string(index=False))

df.to_csv("student_performance.csv", index=False)

print("\nDataset saved successfully!")


df = pd.read_csv("student_performance.csv")

print("\nFIRST FIVE RECORDS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())


df = df.drop_duplicates()

numeric_columns = [
    "Attendance",
    "Assignment_Score",
    "Midterm",
    "Final",
    "Total"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].median())

text_columns = ["Name", "Gender", "Course", "Subject", "Result"]

for col in text_columns:
    df[col] = df[col].fillna("Unknown")

df["Total"] = (
    df["Assignment_Score"] +
    df["Midterm"] +
    df["Final"]
)

df["Result"] = np.where(
    df["Total"] >= 40,
    "Pass",
    "Fail"
)

print("\nDATA CLEANED SUCCESSFULLY!")


print("\n========== BASIC STATISTICS ==========")

print("Average Marks:", round(df["Total"].mean(), 2))

print("Median Marks:", df["Total"].median())

print("Maximum Marks:", df["Total"].max())

print("Minimum Marks:", df["Total"].min())

print("Standard Deviation:", round(df["Total"].std(), 2))


print("\n========== SUBJECT-WISE ANALYSIS ==========")

subject_average = df.groupby("Subject")["Total"].mean()

print("\nAverage Marks by Subject:")
print(subject_average)

subject_pass = df.groupby("Subject")["Result"].apply(
    lambda x: (x == "Pass").mean() * 100
)

print("\nSubject-wise Pass Percentage:")
print(subject_pass.round(2))


print("\n========== ATTENDANCE ANALYSIS ==========")

correlation = df["Attendance"].corr(df["Final"])

print("Correlation between Attendance and Final Marks:")
print(correlation)

low_attendance = df[df["Attendance"] < 75]

print("\nStudents with Attendance Below 75%:")

print(low_attendance[
    ["Student_ID", "Name", "Attendance", "Total", "Result"]
].to_string(index=False))

print("\nTotal Students with Low Attendance:", len(low_attendance))


conditions = [
    df["Total"] >= 85,
    df["Total"] >= 70,
    df["Total"] >= 50
]

groups = [
    "Excellent",
    "Good",
    "Average"
]

df["Performance_Group"] = np.select(
    conditions,
    groups,
    default="Needs Improvement"
)

print("\n========== PERFORMANCE GROUPS ==========")

print(df[["Name", "Total", "Performance_Group"]].to_string(index=False))

print("\nNumber of Students in Each Group:")

print(df["Performance_Group"].value_counts())


print("\n========== TOP 10 STUDENTS ==========")

top_students = df.sort_values(
    by="Total",
    ascending=False
).head(10)

print(top_students[
    ["Student_ID", "Name", "Subject", "Total", "Result"]
].to_string(index=False))


print("\n========== GENDER-WISE ANALYSIS ==========")

gender_performance = df.groupby("Gender")["Total"].mean()

print(gender_performance)


print("\n========== COURSE-WISE ANALYSIS ==========")

course_performance = df.groupby("Course")["Total"].mean()

print(course_performance)


plt.figure(figsize=(8, 5))

subject_average.plot(kind="bar")

plt.title("Subject-Wise Average Performance")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("chart1_subject_performance.png")
plt.show()

plt.figure(figsize=(6, 6))

df["Result"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Result Distribution")
plt.ylabel("")

plt.tight_layout()
plt.savefig("chart2_result_distribution.png")
plt.show()

plt.figure(figsize=(8, 5))

plt.hist(
    df["Attendance"],
    bins=10,
    edgecolor="black"
)

plt.title("Student Attendance Distribution")
plt.xlabel("Attendance Percentage")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("chart3_attendance_distribution.png")
plt.show()


plt.figure(figsize=(9, 5))

plt.bar(
    top_students["Name"],
    top_students["Total"]
)

plt.title("Top 10 Students by Total Marks")
plt.xlabel("Student Names")
plt.ylabel("Total Marks")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("chart4_top_students.png")
plt.show()


plt.figure(figsize=(8, 5))

plt.scatter(
    df["Attendance"],
    df["Final"]
)

plt.title("Attendance vs Final Marks")
plt.xlabel("Attendance Percentage")
plt.ylabel("Final Marks")

plt.tight_layout()
plt.savefig("chart5_attendance_vs_marks.png")
plt.show()


print("\n========== FINAL PROJECT INSIGHTS ==========")

print("1. Overall Average Marks:",
      round(df["Total"].mean(), 2))

print("2. Highest Marks:",
      df["Total"].max())

print("3. Lowest Marks:",
      df["Total"].min())

print("4. Total Passed Students:",
      (df["Result"] == "Pass").sum())

print("5. Total Failed Students:",
      (df["Result"] == "Fail").sum())

print("6. Subject with Highest Average Marks:",
      subject_average.idxmax())

print("7. Subject with Lowest Average Marks:",
      subject_average.idxmin())

print("8. Students with Attendance Below 75%:",
      len(low_attendance))

print("9. Performance Group with Maximum Students:",
      df["Performance_Group"].value_counts().idxmax())

print("10. Attendance and Final Marks Correlation:",
      round(correlation, 2))


df.to_csv("student_performance_cleaned.csv", index=False)

print("\n==========================================")
print("       PROJECT COMPLETED SUCCESSFULLY")
print("==========================================")

print("Original Dataset Saved.")
print("Cleaned Dataset Saved.")
print("All 5 Graphs Generated.")