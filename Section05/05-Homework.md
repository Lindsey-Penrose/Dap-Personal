# 5. Python Homework

**<ins>Name homework file</ins>**: *Week5-Homework* (this can be a Python file or a Jupyter Notebook file)

<br>

<ins>Use markdown formatting for the following questions</ins>: 
1. What does Pandas stand for?
2. What are the 2 collections used in Pandas?
3. Name 4 things Pandas can do for us.
4. To permanently sort a DataFrame, which keyword should one use with the `df.sort()` method?
5. What is a CSV
6. When cleaning data what values do we not like in our data?

<br>

#### **Please Complete this Coding Exercise:**

7. Import NumPy, use one of the NumPy methods and create an array with a shape of ... (2, 3, 2). You can use the reshape method -- `.reshape()`
8. Use NumPy `.linspace()` to create an array with 6 linearly spaced values between 0 and 20
9. Make a Deep Copy of the above array
10. Using NumPy, 'broadcast' the multiplication of the following 2 arrays below to a 2-D array using the `newaxis` parameter ...
    - [0.71, 0.1, 0.24, 0.3]
    - [0.8, 0.59, 1.0, 1.11]
11. Concatenate these 3 arrays into a new array named 'newArray'...
    ```python
            ([[25, 16]])
            ([[11, 2], [13, 4]])
            ([[7, 81], [5, 6], [11, 12]])
    ```

12. Sort 'newArray' in order into 'sortedArray'
13. Reshape the 'sortedArray' array, into a new array called 'reshapedArray', so it has 2 dimensions with a size of 2, 3.
14. Unpack the array tuples from the above 'reshapedArray'  into 4 well named variables. Print the 4 variables.
15. Combined and sort the following arrays into one called 'comboArray' ...

    ```python
        one = ([10, 11, 12, 13, 14, 15, 16, 17])
        two = ([20, 21, 22, 23, 24, 25, 26, 27])
        three = ([ 0, 1, 2, 3, 4, 5, 6, 7])
    ```
16. Take 'comboArray' and perform the following slicing activities:
    - print sec1 - the 2nd element
    - print sec2 - all elements from the 3rd element to the last
    - print sec3 - all elements from the 4th to the 14th elements
    - print sec4 - the last 6 elements
    - print sec5 - all element from #0 up to and including #15, using the negative number method, i.e. taking a section from the end.
    - print sec6 - from #20 every even element to the end
    - print sec7 - from the last element moving forward, every 5th element.
17. Using simple math operations, broadcast the addition `(+)`, division `(/)`, and multiplication `(*)` operations for these 2 arrays --

    ```python
        ([[[ 0.0,  0.0,  0.10], [10.0, 10.30, 10.01]],
            [[20.0, 20.02, 20.10], [30.0, 31.0, 30.30]],
            [[40.40, 24.0, 40.0], [15.0, 15.5, 25.5]]])

        ([[17.0, 70.0, 10.7]])
    ```
18. Use the NumPy Arithmetic functions to do the subtraction of the above two arrays in pont #7.
19. Using modulo find all elements that are divisible by 3 from the multi-dimensional array under point #7 above.
20. Using `Series`, create a `DataFrame` that looks like this:

    | Ingredients | Quantity | Unit |
    |----|----|----|
    | Flour | 4 | cups |
    | Milk | 1 | cup |
    | Eggs | 2 | large |
    | Spam | 1 | can |

    Name: Dinner, dtype: object

21. Take this data and create a DataFrame named studentData
    ```Python
        {'Name': ['Jai', 'janusha', 'Gaurav', 'Anuj'],
            'Height': [5.1, 6.2, 5.1, 5.2],
            'Qualification': ['Msc', 'MA', 'Msc', 'Msc'],
            'address': ['Delhi', 'Doha', 'Chennai', 'Dakhar'],
            'Age': [21, 23, 24, 21],
            'Pets': ['Dog', 'Bunny', 'Chinchilla', 'Parrot'],
            'sport': ['Darts', 'Basketball', 'PaddleBoarding', 'Cricket']
        }
    ```

22. Add a new column to the DataFrame with the following deserts:
        ["ice cream", "Cashew Fudge", "waffels", "Carrot Halwa"]
23. Sort the 'studentData' DataFrame in Ascending order -- Sorting by column 'Name' and then "address"
24. Save this `DataFrame` here below to disc as a `.CSV` file with the name `cows_and_goats.csv`:

    ```python
        df = pd.DataFrame({'Cows': [12, 20], 'Goats': [22, 19]}, index=['Year 1', 'Year 2'])
    ```

25. (A) Using Pandas, make your own .CSV file with data on vegetables and save it. (B) Using Pandas, make a change to your CSV file, and save a copy with a different name.

<br>

#### When done with homework:
- **Due Date**: The following Monday before class
- **Reminder**: <ins>Name Homework File</ins>: *Week5-Homework*
- Add the homework to your Homework repo
- Use  `git add .`, `git commit -m "message"`, and `git push` to upload your homework changes to GitHub in the cloud
- Create a JIRA ticket to indicate that your Homework is ready for review:
    - <ins> In the "Summary" box</ins>: Include First Name and Last Initial, plus a short description in the Summary box (Ex: Jane D. Homework 5 Complete)
    - <ins> In the "Description" box</ins>: Include GitHub repo url 

------------------------------------------------------------------------------------

<br>

#### Final Note: 
**<ins>Goal from this past week</ins>**: 
    - Expanded knowledge regarding NumPy
    - Understanding broadcasting
    - Introduction to Pandas
    - Knowledge and ability on how to upload documents using Pandas