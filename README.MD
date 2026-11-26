# 🔐 Password Strength Checker

**CodeLab | 100 Days of Code | Python Edition | Day 02**

A simple Python application that evaluates password strength based on length, character variety, and common password patterns.

## 🚀 Features

- Evaluates password length.
- Checks for lowercase letters.
- Checks for uppercase letters.
- Checks for numbers.
- Checks for special characters.
- Detects common passwords and predictable patterns.
- Provides personalized suggestions to improve password strength.
- Displays a visual score bar in the terminal.

## 📊 Password Evaluation

The application uses six possible points:

| Criterion | Points |
|---|---:|
| At least 12 characters | 2 |
| Between 8 and 11 characters | 1 |
| Lowercase letters | 1 |
| Uppercase letters | 1 |
| Numbers | 1 |
| Special characters | 1 |

Passwords shorter than 8 characters cannot receive more than 3 points.

### Strength Classification

| Score | Classification |
|---|---|
| 0–3 | Weak |
| 4–5 | Medium |
| 6 | Strong |

Common passwords, such as `123456`, `password`, and `qwerty`, are automatically classified as Weak.

## 🛠️ Technologies

- Python 3
- `string` module
- Conditional statements
- Functions
- Loops
- List comprehensions and generator expressions

No external libraries are required.

## 💻 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/CodeLab-adm/password-strength-checker.git
```

### 2. Navigate to the project directory

```bash
cd password-strength-checker
```

### 3. Run the application

```bash
python3 main.py
```

## 🖥️ Example Output

```text
Enter a password (or 'q' to quit): ************

Score: 6/6 ██████
Strength: Strong

```

The application also provides suggestions when a password does not meet the evaluation criteria.

## ⚠️ Disclaimer

This project uses a basic heuristic to estimate password strength. It does not guarantee password security, check data breaches, or evaluate every possible weakness.

The common password list is limited and intended for educational purposes.

## 🎯 Project Goal

This project is part of **100 Days of Code: Python Edition**, an initiative by CodeLab to build practical projects, improve programming skills, and share the learning journey.

**One day. One project. One step forward.**

---

**CodeLab**  
*We don't just write code. We build things.*