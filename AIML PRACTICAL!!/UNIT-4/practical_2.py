# Bayesian Network

P_B = 0.001
P_E = 0.002

P_A_B_E = 0.95

P_A = P_A_B_E * P_B * P_E

print("Probability of Burglary:", P_B)
print("Probability of Earthquake:", P_E)
print("Joint Probability:", P_A)

#------------OUTPUT----------
# Probability of Burglary: 0.001
# Probability of Earthquake: 0.002
# Joint Probability: 1.9e-06