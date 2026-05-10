"""
Pseudocode
 
Input year
If year is divisible by 400
    Display Leap Year
Else if year is divisible by 4 and not divisible by 100
    Display Leap Year
Else
    Display Not a Leap Year
"""

year = int(input("Enter year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 4 == 0 and year % 100 != 0:
    print("Leap Year")
else:
    print("Not a Leap Year")
