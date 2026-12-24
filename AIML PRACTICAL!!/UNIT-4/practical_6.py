# Alpha Beta Pruning

tree = [
    [3, 5, 6],
    [2, 9, 1],
    [0, -1, 4]
]

visited = 0

def minimax(node, alpha, beta, is_max):

    global visited

    if isinstance(node, int):
        visited += 1
        return node

    if is_max:
        best = -999

        for child in node:
            best = max(best, minimax(child, alpha, beta, False))
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = 999

        for child in node:
            best = min(best, minimax(child, alpha, beta, True))
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best

result = minimax(tree, -999, 999, True)

print("Best Value:", result)
print("Nodes Visited:", visited)

#-----------OUTPUT-------------
# Best Value: 3
# Nodes Visited: 5