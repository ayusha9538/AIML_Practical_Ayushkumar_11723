

#    Experiment 18: Write a Python program to build a rule-based Expert System for Fault Diagnosis (e.g., car trouble) using IF-THEN production rules.




from ast import Is


print("===== CAR FAULT DIAGNOSIS EXPERT SYSTEM =====")

battery = input("Is the battery working properly? (yes/no): ")
fuel = input("Is fuel available? (yes/no): ")
engine = input("Is the engine overheating? (yes/no): ")
sound = input("Is there an unusual noise? (yes/no): ")
start = input("Is the car starting? (yes/no): ")

print("\n===== DIAGNOSIS RESULT =====")

# Rule 1
if battery == "no":
    print("Problem: Battery is weak or dead.")
    print("Solution: Charge or replace the battery.")

# Rule 2
elif fuel == "no":
    print("Problem: Fuel is empty.")
    print("Solution: Refill the fuel tank.")

# Rule 3
elif engine == "yes":
    print("Problem: Engine overheating.")
    print("Solution: Check coolant and radiator.")

# Rule 4
elif sound == "yes":
    print("Problem: Unusual engine noise.")
    print("Solution: Check engine components.")

# Rule 5
elif start == "no":
    print("Problem: Starter motor problem.")
    print("Solution: Check the starter motor.")

else:
    print("No major car fault detected.")

print("\nDiagnosis Completed.")





# output:
# ===== CAR FAULT DIAGNOSIS EXPERT SYSTEM =====
# Is the battery working properly? (yes/no): yes
# Is fuel available? (yes/no): no
# Is the engine overheating? (yes/no): yes
# Is there an unusual noise? (yes/no): yes
# Is the car starting? (yes/no): no

# ===== DIAGNOSIS RESULT =====
# Problem: Fuel is empty.
# Solution: Refill the fuel tank.

# Diagnosis Completed.