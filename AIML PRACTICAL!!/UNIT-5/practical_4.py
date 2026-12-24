# Bias Variance Tradeoff

models = ["Simple", "Medium", "Complex"]

training_error = [30, 10, 2]
testing_error = [32, 12, 25]

for i in range(3):
    print("\nModel:", models[i])
    print("Training Error:", training_error[i])
    print("Testing Error:", testing_error[i])

print("\nConclusion:")
print("Simple model: High Bias")
print("Complex model: High Variance")

#---------output---------
# Model: Simple
# Training Error: 30
# Testing Error: 32

# Model: Medium
# Training Error: 10
# Testing Error: 12

# Model: Complex
# Training Error: 2
# Testing Error: 25

# Conclusion:
# Simple model: High Bias
# Complex model: High Variance