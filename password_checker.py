import re

password = input("Enter your password: ")

print(password)

score = 0


#check password length and character types
if len(password) >= 8:
    score += 1

if re.search(r"[a-z]", password):
    score += 1

if re.search(r"[A-Z]", password):
    score += 1

if re.search(r"\d", password):
    score += 1

if re.search(r"[!@#$%^&*()-+]", password):
    score += 1

print(f"Password strength: {score}/5")


#convert score to strength level
if score == 5:
    print("Your password is strong.")

elif score >= 3:
    print("Your password is moderate.")    

else:
    print("Your password is weak.")


#give feedback on how to improve password strength
if len(password) < 8:
    print("Your password is too short. Consider using at least 8 characters.")

if not re.search(r"[a-z]", password):
    print("Your password should include at least one lowercase letter.")

if not re.search(r"[A-Z]", password):
    print("Your password should include at least one uppercase letter.")

if not re.search(r"[0-9]", password):
    print("Your password should include at least one digit.")

if not re.search(r"[!@#$%^&*()-+]", password):
    print("Your password should include at least one special character (!@#$%^&*()-+).")
