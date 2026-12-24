# Confidence Factor

rules = {
    "Fever": 0.8,
    "Cough": 0.7,
    "Headache": 0.6
}

total = sum(rules.values())
average = total / len(rules)

print("Confidence Values:", rules)
print("Total Confidence:", round(total, 2))
print("Average Confidence:", round(average, 2))

if average >= 0.7:
    print("High Confidence")
else:
    print("Low Confidence")


#----------OUTPUT--------
# Confidence Values: {'Fever': 0.8, 'Cough': 0.7, 'Headache': 0.6}
# Total Confidence: 2.1
# Average Confidence: 0.7
# High Confidence