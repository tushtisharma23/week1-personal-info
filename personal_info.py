# Name: Tushti Sharma
# Project: Personal Information Program

print("Welcome to Personal Information Program")

name = "Tushti"
age = 19
city = "Faridabad"
hobby = "Dancing"

food = input("Enter your favorite food: ")
color = input("Enter your favorite color: ")

if food == "":
    food = "Not Provided"

if color == "":
    color = "Not Provided"

months = age * 12

print("\n========== DETAILS ==========")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Hobby: {hobby}")
print(f"Favorite Food: {food}")
print(f"Favorite Color: {color}")
print(f"Age in months: {months}")

print("\nThank you for using the program!")