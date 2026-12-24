# Student Performance Prediction

attendance = float(input("Enter attendance: "))
marks = float(input("Enter internal marks: "))

if attendance >= 75 and marks >= 20:
    print("Prediction: Pass")

elif attendance >= 75 and marks >= 15:
    print("Prediction: Average")

else:
    print("Prediction: At Risk")

#-----------output------------
# Enter attendance: 85
# Enter internal marks: 25