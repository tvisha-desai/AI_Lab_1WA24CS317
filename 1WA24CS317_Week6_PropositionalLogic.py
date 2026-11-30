
# Truth Table Enumeration Algorithm
# Propositional Logic

# Function to evaluate implication
def implies(a, b):
    return not a or b


# Generate all possible truth assignments
print("P\tQ\tR\tQ->P\tP->~Q\tQ V R\tKB")

models = []

for P in [True, False]:
    for Q in [True, False]:
        for R in [True, False]:

            # Knowledge Base sentences
            s1 = implies(Q, P)
            s2 = implies(P, not Q)
            s3 = Q or R

            # Complete Knowledge Base
            KB = s1 and s2 and s3

            print(
                int(P), "\t",
                int(Q), "\t",
                int(R), "\t",
                int(s1), "\t",
                int(s2), "\t",
                int(s3), "\t",
                int(KB)
            )

            if KB:
                models.append((P, Q, R))


# Display models where KB is true
print("\nModels where KB is TRUE:")
for model in models:
    print(model)


# Check entailment
queries = {
    "R": lambda P, Q, R: R,
    "R -> P": lambda P, Q, R: implies(R, P),
    "Q -> R": lambda P, Q, R: implies(Q, R)
}

print("\nENTAILMENT RESULTS")

for query, function in queries.items():

    entails = True

    for P, Q, R in models:
        if not function(P, Q, R):
            entails = False
            break

    if entails:
        print("KB entails", query, ": TRUE")
    else:
        print("KB entails", query, ": FALSE")
