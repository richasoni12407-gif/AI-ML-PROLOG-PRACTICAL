# Practical 16: Semantic Network and Forward Chaining

knowledge = {
    "Dog": ["Animal"],
    "Animal": ["LivingThing"],
    "Cat": ["Animal"]
}

def forward_chain(item, visited=None):
    if visited is None:
        visited = set()
    for fact in knowledge.get(item, []):
        if fact not in visited:
            print(item, "is a", fact)
            visited.add(fact)
            forward_chain(fact, visited)

forward_chain("Dog")
