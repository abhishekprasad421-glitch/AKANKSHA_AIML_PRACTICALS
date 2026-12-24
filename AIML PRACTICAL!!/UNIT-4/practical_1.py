# Bayes Theorem

prior = 0.01
sensitivity = 0.90
false_positive = 0.05

positive = (sensitivity * prior) + (
    false_positive * (1 - prior)
)

posterior = (sensitivity * prior) / positive

print("Prior Probability:", prior)
print("Probability of Positive Test:", round(positive, 4))
print("Posterior Probability:", round(posterior, 4))
print("Posterior Percentage:", round(posterior * 100, 2), "%")

#----------------OUTPUT----------------
# Prior Probability: 0.01
# Probability of Positive Test: 0.0585
# Posterior Probability: 0.1538
# Posterior Percentage: 15.38 %