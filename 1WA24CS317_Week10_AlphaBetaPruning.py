
# Alpha-Beta Pruning Algorithm

pruned_nodes = []

def alpha_beta(values, depth, index, maximizing, alpha, beta, path):

    # If leaf node is reached
    if depth == 0:
        return values[index]

    if maximizing:
        best = float('-inf')

        for i in range(2):
            child_path = path + ("L" if i == 0 else "R")

            value = alpha_beta(
                values, depth - 1,
                index + i * (2 ** (depth - 1)),
                False, alpha, beta, child_path
            )

            if value > best:
                best = value

            alpha = max(alpha, best)

            # Alpha-Beta cutoff
            if alpha >= beta:
                for j in range(i + 1, 2):
                    skipped_path = path + ("L" if j == 0 else "R")
                    pruned_nodes.append(skipped_path)
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            child_path = path + ("L" if i == 0 else "R")

            value = alpha_beta(
                values, depth - 1,
                index + i * (2 ** (depth - 1)),
                True, alpha, beta, child_path
            )

            if value < best:
                best = value

            beta = min(beta, best)

            # Alpha-Beta cutoff
            if alpha >= beta:
                for j in range(i + 1, 2):
                    skipped_path = path + ("L" if j == 0 else "R")
                    pruned_nodes.append(skipped_path)
                break

        return best


# Main Program

print("ALPHA-BETA PRUNING")

values = []

print("Enter the 8 leaf node values:")

for i in range(8):
    value = int(input("Leaf " + str(i + 1) + ": "))
    values.append(value)

result = alpha_beta(
    values, 3, 0, True,
    float('-inf'), float('inf'), "Root"
)

print("\nRoot Node Value:", result)

print("Optimal Path: Root ->", "Left" if result == max(
    max(values[0:2]), max(values[2:4])
) else "Right")

print("\nPruned Subtrees:")

if len(pruned_nodes) == 0:
    print("No nodes were pruned.")
else:
    for node in pruned_nodes:
        print(node)
