# Eligibility Checker

age = int(input("Enter your age: "))

# Voting eligibility
if age >= 18:
    print("Eligible for Voting")
else:
    print("Not Eligible for Voting")

# Driving eligibility (example rule)
if age >= 18:
    print("Eligible for Driving Test")
else:
    print("Not Eligible for Driving Test")

# Employment eligibility (example rule)
if age >= 18:
    print("Eligible for Employment")
else:
    print("Not Eligible for Employment")

#---------OUTPUT----------
# Enter your age: 20
# Eligible for Voting
# Eligible for Driving Test
# Eligible for Employment