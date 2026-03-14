### First commit to test the functionality of git.

password = input("Enter your password: ")

length = len(password)

has_number = False
has_uppercase = False

for char in password:
    if char.isdigit():
        has_number = True
    elif char.isupper():
        has_uppercase = True

if length >= 8 and has_number and has_uppercase:
    print("Your password is strong.")
else:
    print("Your password is weaak.")