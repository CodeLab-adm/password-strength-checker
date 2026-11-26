# CODELAB | 100 DAYS OF CODE
# PYTHON EDITION
# DAY 02: PASSWORD STRENGTH CHECKER

import string 

COMMON_PASSWORDS = {'123456', 'password', 'qwerty', 'abc123', 'letmein', 'admin', 'iloveyou'}
MAX_SCORE = 6

def check_password(password):
    tips = []

    if any(common in password.lower() for common in COMMON_PASSWORDS):
        return "Weak", 0, ["COntains a very common password."]

    score = 0

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters (12+ is better).")

    checks = [
        (string.ascii_lowercase, "Add lowercase letters."),
        (string.ascii_uppercase, "Add uppercase letters."),
        (string.digits, "Add numbers."),
        (string.punctuation, "Add symbols."),
    ]
    for group, tip in checks:
        if any (char in group for char in password):
            score += 1
        else:
            tips.append(tip)

    # too short: can never be better than Weak
    if len(password) < 8:
        score = min(score, 3)

    if score < 4:
        strength = "Weak"
    elif score < MAX_SCORE:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, score, tips

if __name__ == "__main__":
    while True:
        password = input("Enter a password (or 'q' to quit): ")
        if password == "q":
            break

        strength, score, tips = check_password(password)
        bar = "█" * score + "░" * (MAX_SCORE - score)
        print(f"Score: {score}/{MAX_SCORE} {bar}")
        print(f"Strength: {strength}")
        for tip in tips:
            print(f"- {tip}")
        print()
