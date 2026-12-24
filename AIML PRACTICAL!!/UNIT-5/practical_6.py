# Loan Approval System

data = [
    (40000, 700, 1),
    (20000, 600, 0),
    (35000, 680, 1),
    (25000, 700, 0),
    (28000, 620, 1),
    (45000, 660, 0)
]

TP = TN = FP = FN = 0

for income, credit, actual in data:

    if income >= 30000 and credit >= 650:
        predicted = 1
    else:
        predicted = 0

    if predicted == 1 and actual == 1:
        TP += 1
    elif predicted == 0 and actual == 0:
        TN += 1
    elif predicted == 1 and actual == 0:
        FP += 1
    else:
        FN += 1

precision = TP / (TP + FP)
recall = TP / (TP + FN)

f1 = 2 * precision * recall / (precision + recall)

print("TP:", TP)
print("TN:", TN)
print("FP:", FP)
print("FN:", FN)

print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 Score:", round(f1, 2))



#-----------OUTPUT----------
# TP: 2
# TN: 2
# FP: 1
# FN: 1
# Precision: 0.67
# Recall: 0.67
# F1 Score: 0.67