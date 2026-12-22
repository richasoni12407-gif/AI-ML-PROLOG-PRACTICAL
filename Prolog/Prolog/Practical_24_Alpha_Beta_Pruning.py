# Practical 24: Alpha-Beta Pruning on a game tree

def alpha_beta(depth, node_index, maximizing, values,
               alpha, beta, max_depth):
    if depth == max_depth:
        return values[node_index]

    if maximizing:
        best = float("-inf")
        for child in range(2):
            value = alpha_beta(
                depth + 1, node_index * 2 + child, False,
                values, alpha, beta, max_depth
            )
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = float("inf")
        for child in range(2):
            value = alpha_beta(
                depth + 1, node_index * 2 + child, True,
                values, alpha, beta, max_depth
            )
            best = min(best, value)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best


leaf_values = [3, 5, 6, 9, 1, 2, 0, -1]
result = alpha_beta(
    0, 0, True, leaf_values,
    float("-inf"), float("inf"), 3
)
print("Best value:", result)
