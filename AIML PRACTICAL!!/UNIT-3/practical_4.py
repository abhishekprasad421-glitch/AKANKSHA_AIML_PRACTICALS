# Semantic Network

knowledge = {
    "Dog": {
        "is_a": "Animal",
        "has": "Tail",
        "can": "Bark"
    },
    "Cat": {
        "is_a": "Animal",
        "has": "Tail",
        "can": "Meow"
    }
}

# Display knowledge
print("Semantic Network:")
for name, facts in knowledge.items():
    print(name, ":", facts)

# Forward Chaining
print("\nForward Chaining:")

for animal, facts in knowledge.items():
    if facts["is_a"] == "Animal":
        print(animal, "is an Animal")
        print(animal, "has", facts["has"])


#---------OUTPUT----------
# Semantic Network:
# Dog : {'is_a': 'Animal', 'has': 'Tail', 'can': 'Bark'}
# Cat : {'is_a': 'Animal', 'has': 'Tail', 'can': 'Meow'}

# Forward Chaining:
# Dog is an Animal
# Dog has Tail
# Cat is an Animal
# Cat has Tail