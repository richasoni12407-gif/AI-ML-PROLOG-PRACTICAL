# Practical 15: Simple unification and resolution demonstration

def unify(term1, term2):
    if term1 == term2:
        return {}
    if term1.startswith("?"):
        return {term1: term2}
    if term2.startswith("?"):
        return {term2: term1}
    return None


print("Unification:")
result = unify("?x", "Socrates")
print("Substitution:", result)

# Resolution example:
# All humans are mortal: NOT Human(x) OR Mortal(x)
# Socrates is human: Human(Socrates)
# Resolving gives: Mortal(Socrates)
print("\\nResolution:")
print("NOT Human(x) OR Mortal(x)")
print("Human(Socrates)")
print("Resolvent: Mortal(Socrates)")
