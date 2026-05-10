"""
Pseudocode

Input password
Count the number of characters in the password
If length is less than 1
    Display Invalid
Else if length is less than 6
    Display Weak
Else if length is greater than 6 and less than or equal to 10
    Display Medium
Else
    Display Strong
"""

password = input("Enter password: ")

password_length = len(password)

if password_length < 1:
    print("Invalid password")
elif password_length < 6:
    print("Weak password")
elif password_length <= 10:
    print("Medium password")
else:
    print("Strong password")
