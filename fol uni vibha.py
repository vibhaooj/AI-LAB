# Unification in First-Order Logic
# Artificial Intelligence Lab - 5th Semester

def is_variable(x):
    return x.islower()


def unify(x, y):
    # If both are same
    if x == y:
        return {}

    # If x is a variable
    if is_variable(x):
        return {x: y}

    # If y is a variable
    if is_variable(y):
        return {y: x}

    return None


# Main program

print("UNIFICATION IN FIRST-ORDER LOGIC")

expr1 = input("Enter first expression: ")
expr2 = input("Enter second expression: ")

# Remove spaces
expr1 = expr1.replace(" ", "")
expr2 = expr2.replace(" ", "")

# Example:
# P(x,John)
# P(Mary,John)

# Extract predicate and arguments
predicate1 = expr1[:expr1.index("(")]
predicate2 = expr2[:expr2.index("(")]

args1 = expr1[expr1.index("(") + 1:-1].split(",")
args2 = expr2[expr2.index("(") + 1:-1].split(",")

# Check predicates
if predicate1 != predicate2:
    print("\nUnification failed.")
    print("Predicate names are different.")

# Check number of arguments
elif len(args1) != len(args2):
    print("\nUnification failed.")
    print("Number of arguments are different.")

else:
    substitution = {}
    success = True

    for a, b in zip(args1, args2):

        result = unify(a, b)

        if result is None:
            success = False
            break

        substitution.update(result)

    if success:
        print("\nUnification successful.")

        if len(substitution) == 0:
            print("No substitution required.")
        else:
            print("Most General Unifier (MGU):")

            for variable, value in substitution.items():
                print(variable, "=", value)

    else:
        print("\nUnification failed.")
