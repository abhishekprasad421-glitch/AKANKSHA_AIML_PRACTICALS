# Car Fault Diagnosis

battery = input("Is battery weak? yes/no: ").lower()
fuel = input("Is fuel empty? yes/no: ").lower()
start = input("Is car starting? yes/no: ").lower()

if battery == "yes":
    print("Problem: Weak Battery")
    print("Solution: Check Battery")

elif fuel == "yes":
    print("Problem: Empty Fuel Tank")
    print("Solution: Check Fuel")

elif start == "no":
    print("Problem: Starting System Fault")
    print("Solution: Get Starting System Checked")

else:
    print("No common fault detected")


#---------OUTPUT----------
# Is battery weak? yes/no: no
# Is fuel empty? yes/no: yes
# Is car starting? yes/no: no
# Problem: Empty Fuel Tank
# Solution: Check Fuel