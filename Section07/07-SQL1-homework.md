# Week 07 Homework and Goals

<br>

## 1. Goal: Mastery of these Knowledge Skills

1. Create databases and database objects
1. Insert data
1. Import text files into tables
1. Query tables

### Create a new SQL database

1. Using the tool of your choice, create a new SQLite database
    1. This repo uses a database named Section07.sqlite

### Import data from CSV files

1. The sample data is in the resources folder of this section.
1. Copy the files to the directory where you are working with SQLite
1. Import the following tables:
    1. departments.csv
    1. grades.csv
    1. students.csv
1. Inspect the subjects.psv file in VS Code
    1. see if you can spot what is different about this file
    1. import subject.csv
1. If you are using DB Browser, then make sure that you write your changes


### Optional - inserting data manually

If you performed the above imports, you **DO NOT** need to do anything in this section. These exercises and data are here if you want to practice the operations from the first SQL session. 

1. Using the data in the following tables to add records to your new database
    - feel free to use the data view tab in DB Browser
    - for extra practice, try writing insert statements
    - for those of you who want to experiment, try creating a CSV file and use the import function to add these records
### Inserting Data
The following is sample data for creating insert commands or performing IDE-based inserts. (This is the same data included in the text files.)
### Subjects

| SubjectId  | SubjectName | DepartmentID |
| ---------- | ----------- | ------------ |
| 1 | Python                        | 1 |
| 2 | Tableau                       | 1 |
| 3 | Painting                      | 2 |
| 4 | Spanish for travelers         | 3 |
| 5 | Spanish 200                   | 3 |
| 6 | NASA during the Shuttle Era   | 4 |
| 7 | Chemistry                     | 5 |
| 8 | Biology                       | 5 |
| 9 | Jazz                          | 6 |
|10 | Independant Study             | 7 |

---

### Students

| StudentId | StudentName |
| --------- | ----------- |
| 1         | Sarah       |
| 2         | Maria       |
| 3         | Brandon     |
| 4         | Stephen     |
| 5         | Ronnie      |
| 6         | Matthew     |
| 7         | Mariah      |
| 8         | Ray         |
| 9         | Brandi      |
| 10        | Hunter      |
| 11        | Sophia      |

---

### Grades

| SubjectId | StudentId | Grade |
| --------- | --------- | ----- |
| 1         | 1         | 85    |
| 3         | 1         | 90    |
| 6         | 1         | 78    |
| 2         | 2         | 99    |
| 4         | 2         | 87    |
| 7         | 2         | 77    |
|           |           |       |
...

There would be many more records to enter here, but everyone is ready to move on.
No one enters data in this way other than DBAs or developers. Business users would use an application to enter and query data, and data analysts usually import their data sets as you did at the start of this assignment.

---
### Query your data

Try to answer the following questions using the data you imported or inserted:
- What is a student's average grade
- What department has the highest average grade
- What student has the single highest grade

---
### Some things to ponder

1. How does the data in each of these tables _relate_ to the others?
2. Does the word intersection mean anything in this context?
3. Why doesn't the Grades table have a primary key
    1. What makes this table unique?
    2. Could / Should it have a primary key



## 2. Goal: Capstone Checklist Points

<br>

By now, you should have identified the question you want to explore in your capstone, along with several candidate data sources. During this week's sessions, you will learn the fundamentals of getting this data into a SQL database and creating queries to explore this data.

---
## 3. Homework: This homework is due by next Monday before class

<br>

Inside your `homework` repo, you might want to create a `week07` folder for any specific non-capstone homework assignments from the past week.

Homework must be committed and pushed to your `homework` repo on GitHub under the `week07` folder created above.

Copy your SQLite database file containing the results of your work on the student records sample database to your week07 folder. Also, include your as *.sql files with your data transformation queries or your saved tabs from DB Browser in a project file. 

Please include comments in your query files with any questions or information that can help the instructors gauge your progress and understanding. 

<br>

## When done with homework

Once finished with your homework, do the following:

- Make sure your homework file is well named
- Add the homework to your Homework folder
- Use  `git add`, `git commit`, and `git push` to upload your homework changes to GitHub in the cloud
- Create a JIRA ticket with your homework repo URL to indicate that your homework is ready for review
