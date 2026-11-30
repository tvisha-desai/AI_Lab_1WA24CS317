
# FOL Resolution

def is_variable(term):
    return term[0].islower()


def apply_substitution_term(term, subst):
    while term in subst and subst[term] != term:
        term = subst[term]
    return term


def apply_substitution_literal(lit, subst):
    pred, args, neg = lit
    args = tuple(apply_substitution_term(a, subst) for a in args)
    return (pred, args, neg)


def unify_terms(a, b, subst):
    a = apply_substitution_term(a, subst)
    b = apply_substitution_term(b, subst)

    if a == b:
        return subst

    if is_variable(a):
        subst[a] = b
        return subst

    if is_variable(b):
        subst[b] = a
        return subst

    return None


def unify_args(args1, args2, subst):
    for a, b in zip(args1, args2):
        subst = unify_terms(a, b, subst)

        if subst is None:
            return None

    return subst


def standardize_apart(clause, suffix):
    mapping = {}
    result = []

    for pred, args, neg in clause:
        new_args = []

        for a in args:
            if is_variable(a):
                if a not in mapping:
                    mapping[a] = a + suffix

                new_args.append(mapping[a])
            else:
                new_args.append(a)

        result.append((pred, tuple(new_args), neg))

    return result


def canonical_key(clause):
    mapping = {}
    result = []

    for pred, args, neg in clause:
        new_args = []

        for a in args:
            if is_variable(a):
                if a not in mapping:
                    mapping[a] = "v" + str(len(mapping))

                new_args.append(mapping[a])
            else:
                new_args.append(a)

        result.append((pred, tuple(new_args), neg))

    return tuple(sorted(result))


def resolve(c1, c2, suffix):
    c2 = standardize_apart(c2, suffix)
    resolvents = []

    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):

            if (l1[0] == l2[0] and
                l1[2] != l2[2] and
                len(l1[1]) == len(l2[1])):

                subst = unify_args(l1[1], l2[1], {})

                if subst is not None:
                    new_clause = []

                    for k, lit in enumerate(c1):
                        if k != i:
                            new_clause.append(
                                apply_substitution_literal(lit, subst)
                            )

                    for k, lit in enumerate(c2):
                        if k != j:
                            new_clause.append(
                                apply_substitution_literal(lit, subst)
                            )

                    unique = []

                    for lit in new_clause:
                        if lit not in unique:
                            unique.append(lit)

                    resolvents.append(unique)

    return resolvents


def resolution(kb, goal):

    # Negate the goal
    clauses = kb + [
        [(goal[0], goal[1], True)]
    ]

    seen = {canonical_key(c) for c in clauses}
    steps = 0

    while steps < 1000:

        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                resolvents = resolve(
                    clauses[i],
                    clauses[j],
                    "_r" + str(steps)
                )

                for resolvent in resolvents:
                    steps += 1

                    # Empty clause means contradiction
                    if len(resolvent) == 0:
                        return True, steps

                    key = canonical_key(resolvent)

                    if key not in seen:
                        seen.add(key)
                        new_clauses.append(resolvent)

        if not new_clauses:
            return False, steps

        clauses.extend(new_clauses)

    return False, steps


# --------------------------------
# KNOWLEDGE BASE
# --------------------------------

kb = [

    # John likes all food
    [
        ('Food', ('x',), True),
        ('Likes', ('John', 'x'), False)
    ],

    # Apple is food
    [
        ('Food', ('Apple',), False)
    ],

    # Vegetables are food
    [
        ('Food', ('Vegetables',), False)
    ],

    # Anything anyone eats and is not killed is food
    [
        ('Eats', ('x', 'y'), True),
        ('Killed', ('x',), False),
        ('Food', ('y',), False)
    ],

    # Anil eats peanuts
    [
        ('Eats', ('Anil', 'Peanuts'), False)
    ],

    # Anil is alive
    [
        ('Alive', ('Anil',), False)
    ],

    # Harry eats everything Anil eats
    [
        ('Eats', ('Anil', 'y'), True),
        ('Eats', ('Harry', 'y'), False)
    ],

    # Alive implies not killed
    [
        ('Alive', ('x',), True),
        ('Killed', ('x',), True)
    ],

    # Not killed implies alive
    [
        ('Killed', ('x',), False),
        ('Alive', ('x',), False)
    ]
]


# --------------------------------
# USER INPUT
# --------------------------------

print("FOL RESOLUTION")
print("------------------------")

person = input("Enter person to check: ").strip().capitalize()
food = input("Enter food item: ").strip().capitalize()

# Query: Likes(person, food)
goal = ('Likes', (person, food))

# --------------------------------
# APPLY RESOLUTION
# --------------------------------

result, steps = resolution(kb, goal)

print("\nResolution Steps:", steps)

if result:
    print("Resolution Successful!")
    print(person, "likes", food)
    print("Empty clause obtained.")
    print("Query is PROVED.")
else:
    print("Resolution Failed!")
    print("Query could not be proved.")
s