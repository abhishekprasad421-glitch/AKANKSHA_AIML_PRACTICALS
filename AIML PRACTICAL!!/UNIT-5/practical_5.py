# Confusion Matrix

TP = 40
TN = 50
FP = 5
FN = 5

accuracy = (TP + TN) / (TP + TN + FP + FN)

print("True Positive:", TP)
print("True Negative:", TN)
print("False Positive:", FP)
print("False Negative:", FN)

print("Accuracy:", accuracy * 100, "%")

#-----------OUTPUT----------
# True Positive: 40
# True Negative: 50
# False Positive: 5
# False Negative: 5
# Accuracy: 90.0 %