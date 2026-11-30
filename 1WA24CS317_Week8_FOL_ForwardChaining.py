
# First Order Logic - Forward Chaining

# Function to match a rule with existing facts
def match(premises, facts, index=0, substitution=None):

    if substitution is None:
        substitution = {}

    if index == len(premises):
        return [substitution]

    results = []

    predicate, arguments = premises[index]

    for fact in facts:

        if fact[0] != predicate:
            continue

        if len(fact) != len(arguments) + 1:
            continue

        new_substitution = substitution.copy()
        valid = True

        for pattern, value in zip(arguments, fact[1:]):

            if pattern.startswith("?"):

                if pattern in new_substitution:
                    if new_substitution[pattern] != value:
                        valid = False
                        break
                else:
                    new_substitution[pattern] = value

            elif pattern != value:
                valid = False
                break

        if valid:
            results.extend(
                match(premises, facts, index + 1, new_substitution)
            )

    return results


# Function to apply forward chaining
def forward_chaining(facts, rules):

    step = 1

    while True:

        new_facts = []

        for premises, conclusion in rules:

            substitutions = match(premises, facts)

            for substitution in substitutions:

                new_fact = (
                    conclusion[0],
                    *[
                        substitution.get(arg, arg)
                        for arg in conclusion[1:]
                    ]
                )

                if new_fact not in facts and new_fact not in new_facts:
                    new_facts.append(new_fact)

        if not new_facts:
            break

        for fact in new_facts:
            facts.append(fact)
            print(f"Step {step}: Derived {fact[0]}({', '.join(fact[1:])})")
            step += 1

    return facts


# Main program
print("FIRST ORDER LOGIC - FORWARD CHAINING")
print("------------------------------------")

# Take user input
person = input("Enter person's name: ").strip()
country = input("Enter country name: ").strip()
missile = input("Enter missile name: ").strip()

# Initial Knowledge Base
facts = [
    ("American", person),
    ("Enemy", country, "America"),
    ("Owns", country, missile),
    ("Missile", missile)
]

# Rules: Premises -> Conclusion
rules = [

    # All missiles are weapons
    (
        [("Missile", ("?x",))],
        ("Weapon", "?x")
    ),

    # Enemy of America is hostile
    (
        [("Enemy", ("?x", "America"))],
        ("Hostile", "?x")
    ),

    # All missiles owned by a country are sold to it by the person
    (
        [
            ("Missile", ("?x",)),
            ("Owns", ("?country", "?x"))
        ],
        ("Sells", person, "?x", "?country")
    ),

    # An American selling weapons to hostile countries is criminal
    (
        [
            ("American", ("?p",)),
            ("Weapon", ("?q",)),
            ("Sells", ("?p", "?q", "?r")),
            ("Hostile", ("?r",))
        ],
        ("Criminal", "?p")
    )
]

# Display initial facts
print("\nInitial Knowledge Base:")

for fact in facts:
    print(fact)

# Apply forward chaining
print("\nForward Chaining Process:")
facts = forward_chaining(facts, rules)

# Take query from user
query = input("\nEnter person to check (Criminal): ").strip()

# Check whether query is proved
print("\nFinal Result:")

if ("Criminal", query) in facts:
    print(query, "is Criminal.")
    print("Query Proved Successfully!")
else:
    print(query, "is NOT proved to be Criminal.")
