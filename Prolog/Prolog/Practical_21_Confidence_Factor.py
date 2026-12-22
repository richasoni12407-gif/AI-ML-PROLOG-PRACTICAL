# Practical 21: Uncertain reasoning using confidence factors

rules = [
    ("Dark clouds", 0.80),
    ("High humidity", 0.70),
    ("Low air pressure", 0.60)
]

print("Rule-based confidence values:")
for condition, confidence in rules:
    print(condition, "->", confidence)

# Simple average confidence for this demonstration.
overall_confidence = sum(cf for _, cf in rules) / len(rules)
print("Average confidence =", round(overall_confidence, 2))
