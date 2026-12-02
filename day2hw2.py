
age = int(input("Enter your age: "))

if age < 18:
    print("Not Eligible")

elif age >= 18 and age <= 30:
    print("Eligible")
    print("Premium = Rs. 5,000")

elif age >= 31 and age <= 45:
    print("Eligible")
    print("Premium = Rs. 7,000")

elif age >= 46 and age <= 60:
    print("Eligible")
    print("Premium = Rs. 10,000")

else:
    print("Not Eligible")
