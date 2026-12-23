# Practical 18: Rule-based expert system for fault diagnosis

problem = "overheating"

if problem == "overheating":
    print("Possible fault: Cooling system problem")
elif problem == "battery":
    print("Possible fault: Weak battery or loose connection")
elif problem == "starting":
    print("Possible fault: Starter motor problem")
else:
    print("Fault not identified")
