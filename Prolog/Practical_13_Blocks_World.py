# Practical 13: Blocks World - check validity of stacking states

def is_valid_state(on, clear, on_table, blocks):
    # Every block must have exactly one support: another block or the table.
    supports = {}
    for block, support in on.items():
        if block in supports:
            return False
        supports[block] = support

    for block in on_table:
        if block in supports:
            return False
        supports[block] = "table"

    if set(supports) != set(blocks):
        return False

    # A block cannot support itself or be placed on an unknown block.
    for block, support in on.items():
        if block == support or support not in blocks:
            return False

    # No block can have more than one block directly on it.
    values = list(on.values())
    if len(values) != len(set(values)):
        return False

    # Clear blocks have nothing on top of them.
    blocks_with_something_on_top = set(on.values())
    if set(clear) != set(blocks) - blocks_with_something_on_top:
        return False

    # Detect cycles in the stacking chain.
    for block in blocks:
        seen = set()
        current = block
        while current in on:
            if current in seen:
                return False
            seen.add(current)
            current = on[current]

    return True


blocks = {"A", "B", "C"}
on = {"B": "A"}       # B is on A
clear = {"B", "C"}    # B and C have nothing on top
on_table = {"A", "C"}

print("Valid stacking state:",
      is_valid_state(on, clear, on_table, blocks))
