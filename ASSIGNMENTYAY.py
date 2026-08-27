# Assignment
'''

Project Question: Student Record Management System (Detailed)

Problem Statement

Design and develop a Student Record Management System in Python that
allows a school to maintain student information using file handling.
The program should be menu-driven, allowing the user to perform
different operations until they choose to exit.

Each student record should contain the following information:

Student ID (Unique)
Student Name
Age
Class
Marks
Grade

All student records must be stored in a file so that the data is
available even after the program is closed and reopened.

________________________________

Functional Requirements

Your program should provide the following options:

1. Add a New Student

Accept student details from the user.
Check that the Student ID is unique.
Automatically calculate the grade based on marks.
Save the record to the file.

________________________________

2. View All Students

Read all records from the file.
Display each student's information in a neat and readable format.

________________________________

3. Search for a Student

Allow the user to search using either:

Student ID
Student Name

If the student exists, display all details; otherwise, display an
appropriate message.

________________________________

4. Update Student Record

Allow the user to update one or more of the following:

Name
Age
Class
Marks

If marks are updated, the grade should also be updated automatically.

________________________________

5. Delete a Student Record

Ask for the Student ID.
If the student exists, remove the record from the file.
If not found, display an error message.

________________________________

6. Display the Topper

Read all student records and display the student with the highest marks.

________________________________

7. Display Statistics

Calculate and display:

Total number of students
Highest marks
Lowest marks
Average marks
Number of students who passed
Number of students who failed

________________________________

8. Sort Records

Allow the user to sort student records by:

Student Name
Student ID
Marks

Display the sorted records.

________________________________

9. Backup Records

Create a copy of the student records file in another file as a backup.

________________________________

10. Exit

Terminate the program.

________________________________

Programming Requirements

Your solution must use:

Functions
At least one class (Student)
File handling (open(), read(), write(), append())
Loops (while, for)
Conditional statements (if, elif, else)
Lists
Dictionaries
Tuples (where appropriate)
os module (for checking if files exist, deleting or renaming files)


=====================================
STUDENT RECORD MANAGEMENT
=====================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Show Topper
7. Show Statistics
8. Sort Records
9. Backup Records
10. Exit

Enter your choice:'''