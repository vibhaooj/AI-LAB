# Forward Chaining - Observation Book
# Artificial Intelligence Lab - 5th Semester

# Initial facts
facts = [
    "American(Robert)",
    "Enemy(CountryA,America)",
    "Missile(M1)",
    "Sold(Robert,M1,CountryA)"
]

print("Initial Facts:")
for fact in facts:
    print(fact)

# Forward Chaining
new_fact_added = True

while new_fact_added:
    new_fact_added = False

    # Rule 1:
    # If a country is an enemy of America,
    # then it is hostile.
    for fact in facts.copy():
        if fact == "Enemy(CountryA,America)":
            new_fact = "Hostile(CountryA)"

            if new_fact not in facts:
                facts.append(new_fact)
                new_fact_added = True
                print("Derived:", new_fact)

    # Rule 2:
    # If something is a missile,
    # then it is a weapon.
    for fact in facts.copy():
        if fact == "Missile(M1)":
            new_fact = "Weapon(M1)"

            if new_fact not in facts:
                facts.append(new_fact)
                new_fact_added = True
                print("Derived:", new_fact)

    # Rule 3:
    # If a person is American,
    # sells a weapon to a hostile country,
    # then the person is criminal.
    if ("American(Robert)" in facts and
        "Sold(Robert,M1,CountryA)" in facts and
        "Weapon(M1)" in facts and
        "Hostile(CountryA)" in facts):

        new_fact = "Criminal(Robert)"

        if new_fact not in facts:
            facts.append(new_fact)
            new_fact_added = True
            print("Derived:", new_fact)


# Final Result
print("\nFinal Facts:")
for fact in facts:
    print(fact)

if "Criminal(Robert)" in facts:
    print("\nConclusion: Robert is criminal.")
else:
    print("\nConclusion: Robert is not criminal.")
