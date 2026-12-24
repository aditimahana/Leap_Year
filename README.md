# Leap Year Checker 📅

A tiny Python project completed as part of **Day 10 of Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp**.

## 📌 Overview

The Leap Year Checker is a simple Python program that determines whether a given year is a leap year.

It applies the Gregorian calendar's leap year rules using conditional statements and modulo operations to check whether a year is divisible by 4, 100 and 400.

## ⚙️ How It Works

1. **User Input:** Asks the user to enter a year.
2. **Divisibility Check:** Checks whether the year is divisible by 4.
3. **Century Year Check:** If the year is divisible by 100, checks whether it is also divisible by 400.
4. **Result:** Prints `True` if the year is a leap year and `False` otherwise.

## 📅 Leap Year Rules

A year is considered a leap year if:

- It is divisible by 4.
- However, if it is divisible by 100, it must also be divisible by 400.

### Examples

| Year | Result | Explanation |
|---|---|---|
| 2024 | True | Divisible by 4. |
| 1900 | False | Divisible by 100 but not 400. |
| 2000 | True | Divisible by 400. |
| 2023 | False | Not divisible by 4. |

## 💻 Skills & Concepts Learned

- **Functions:** Defining and calling functions using `def`.
- **User Input:** Collecting input using `input()`.
- **Type Conversion:** Converting user input into integers using `int()`.
- **Conditional Statements:** Applying nested `if`, `else` statements.
- **Modulo Operator (`%`):** Checking divisibility and calculating remainders.
- **Boolean Logic:** Producing `True` or `False` results.
- **Problem-Solving:** Translating mathematical rules into logical programming conditions.

## 🚀 Running the Program

1. Ensure Python is installed on your computer.
2. Clone or download this repository.
3. Open the project in your preferred Python IDE.
4. Run the program.
5. Enter a year when prompted.
6. View the resulting Boolean value.

## 🌱 Future Improvements

- Return Boolean values instead of printing them directly.
- Add input validation for invalid entries.
- Allow users to check multiple years without restarting.
- Display a descriptive message instead of simply printing `True` or `False`.

## 📚 Learning Source

**Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp — Day 10.**

This tiny project was completed as part of my journey towards strengthening my Python fundamentals and developing logical problem-solving skills.
