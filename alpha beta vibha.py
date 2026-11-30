# Alpha-Beta Pruning with User Input

def alpha_beta(node, depth, alpha, beta, maximizing):
    
    # Leaf node
    if depth == 0:
        return node

    if maximizing:
        best = float('-inf')

        for child in node:
            value = alpha_beta(child, depth - 1, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            # Beta cutoff
            if alpha >= beta:
                print("Branch pruned!")
                break

        return best

    else:
        best = float('inf')

        for child in node:
            value = alpha_beta(child, depth - 1, alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)

            # Alpha cutoff
            if alpha >= beta:
                print("Branch pruned!")
                break

        return best


# Taking user input
print("Enter 8 leaf node values:")

a = int(input("Leaf 1: "))
b = int(input("Leaf 2: "))
c = int(input("Leaf 3: "))
d = int(input("Leaf 4: "))
e = int(input("Leaf 5: "))
f = int(input("Leaf 6: "))
g = int(input("Leaf 7: "))
h = int(input("Leaf 8: "))


# Creating the game tree
tree = [
    [
        [a, b],
        [c, d]
    ],
    [
        [e, f],
        [g, h]
    ]
]


# Apply Alpha-Beta Pruning
result = alpha_beta(
    tree,
    3,
    float('-inf'),
    float('inf'),
    True
)

print("\nRoot value =", result)
