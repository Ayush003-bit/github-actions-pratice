# This code is written for checking the leap year
# Leap year functioning
# Python program to check if year is a leap year or not

year = 2000

if (year % 400 == 0) or ((year % 4 == 0) and (year % 100 != 0)):
    print(f"{year} is a leap year")

else:
    print(f"{year} is not a leap year")
