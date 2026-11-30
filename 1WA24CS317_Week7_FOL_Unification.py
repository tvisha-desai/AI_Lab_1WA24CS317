
import re

# Check whether a term is a variable
def is_variable(term):
    return term.islower() and "(" not in term

# Find substitutions
def unify(x, y, substitutions):

    if x == y:
        return True

    if is_variable(x):
        if x in substitutions:
            return unify(substitutions[x], y, substitutions)

        if y in substitutions:
            y = substitutions[y]

        if x in y:
            return False

        substitutions[x] = y
        return True

    if is_variable(y):
        return unify(y, x, substitutions)

    # Handle function terms
    if "(" in x and "(" in y:
        name1, args1 = x.split("(", 1)
        name2, args2 = y.split("(", 1)

        if name1 != name2:
            return False

        args1 = args1[:-1].split(",")
        args2 = args2[:-1].split(",")

        if len(args1) != len(args2):
            return False

        for a, b in zip(args1, args2):
            if not unify(a.strip(), b.strip(), substitutions):
                return False

        return True

    return False


# Read expressions from user
expr1 = input("Enter first expression: ").strip()
expr2 = input("Enter second expression: ").strip()

# Extract predicate names and arguments
def parse(expression):
    match = re.fullmatch(r'\s*(\w+)\s*\((.*)\)\s*', expression)

    if not match:
        return None

    predicate = match.group(1)
    arguments = match.group(2)

    # Split arguments, considering nested functions
    args = []
    depth = 0
    current = ""

    for ch in arguments:
        if ch == ',' and depth == 0:
            args.append(current.strip())
            current = ""
        else:
            current += ch
            if ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1

    if current.strip():
        args.append(current.strip())

    return predicate, args


p1 = parse(expr1)
p2 = parse(expr2)

substitutions = {}

if p1 is None or p2 is None:
    print("Invalid expression")

elif p1[0] != p2[0]:
    print("Unification Failed: Predicate symbols are different")

elif len(p1[1]) != len(p2[1]):
    print("Unification Failed: Number of arguments are different")

else:
    success = True

    for a, b in zip(p1[1], p2[1]):
        if not unify(a, b, substitutions):
            success = False
            break

    if success:
        print("\nUnification Successful!")
        print("Substitutions:")

        if substitutions:
            for key, value in substitutions.items():
                print(key, "=", value)
        else:
            print("No substitutions required")

        print("\nUnified Expression:")
        result = []

        for arg in p1[1]:
            while arg in substitutions:
                arg = substitutions[arg]
            result.append(arg)

        print(p1[0] + "(" + ", ".join(result) + ")")

    else:
        print("\nUnification Failed!")
