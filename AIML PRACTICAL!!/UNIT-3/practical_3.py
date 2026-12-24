# Unification and Resolution

def unify(x, y):
    if x == y:
        return True
    elif x.islower():
        return True
    elif y.islower():
        return True
    else:
        return False

# Facts and rules
knowledge = [
    ("Human", "Socrates"),
    ("Mortal", "Socrates")
]

# Check theorem
if unify("Socrates", "Socrates"):
    print("Unification Successful")

if ("Mortal", "Socrates") in knowledge:
    print("Theorem Proved: Socrates is Mortal")
else:
    print("Theorem Not Proved")

#----------OUTPUT----------
# Unification Successful
# Theorem Proved: Socrates is Mortal