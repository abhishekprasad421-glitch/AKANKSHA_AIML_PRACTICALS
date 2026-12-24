# Naive Bayes Classifier

data = [
    ["Sunny", "Weak", "No"],
    ["Sunny", "Strong", "No"],
    ["Rainy", "Weak", "Yes"],
    ["Rainy", "Strong", "No"],
    ["Cloudy", "Weak", "Yes"],
    ["Cloudy", "Strong", "Yes"]
]

# Count classes
yes = [r for r in data if r[2] == "Yes"]
no = [r for r in data if r[2] == "No"]

# Prediction input
outlook = "Cloudy"
wind = "Weak"

# Calculate probabilities
p_yes = len(yes) / len(data)
p_no = len(no) / len(data)

for value, col in [(outlook, 0), (wind, 1)]:
    p_yes *= sum(r[col] == value for r in yes) / len(yes)
    p_no *= sum(r[col] == value for r in no) / len(no)

print("Probability Yes:", round(p_yes, 4))
print("Probability No:", round(p_no, 4))

if p_yes > p_no:
    print("Prediction: Yes")
else:
    print("Prediction: No")

#---------OUTPUT----------
# Probability Yes: 0.1667
# Probability No: 0.0
# Prediction: Yes