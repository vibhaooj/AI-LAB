# First Order Logic Resolution
# User Input Version

print("=== FIRST ORDER LOGIC RESOLUTION ===")

person = input("Enter person's name: ")
food = input("Enter food item: ")

print("\nEnter the query:")
query = input("Does " + person + " like " + food + "? (yes/no): ")

# Convert input to proper format
person = person.capitalize()
food = food.capitalize()

print("\nKnowledge Base:")
print(person, "likes all kinds of food.")
print(food, "is a food.")
print("Anil eats", food, "and is alive.")
print("Anyone who is alive is not killed.")

print("\nQuery: likes(" + person + ", " + food + ")")

# Negate query
print("Negated Query: NOT likes(" + person + ", " + food + ")")

print("\n--- Resolution Steps ---")

# Step 1
print("\nStep 1:")
print("not_food(x) OR likes(" + person + ",x)")
print("not_likes(" + person + "," + food + ")")
print("Unification: x =", food)
print("Result: not_food(" + food + ")")

# Step 2
print("\nStep 2:")
print("not_food(" + food + ")")
print("not_eats(y,z) OR killed(y) OR food(z)")
print("Unification: z =", food)
print("Result: not_eats(y," + food + ") OR killed(y)")

# Step 3
print("\nStep 3:")
print("not_eats(y," + food + ") OR killed(y)")
print("eats(Anil," + food + ")")
print("Unification: y = Anil")
print("Result: killed(Anil)")

# Step 4
print("\nStep 4:")
print("alive(Anil)")
print("alive(x) -> not_killed(x)")
print("Result: not_killed(Anil)")

# Step 5
print("\nStep 5:")
print("killed(Anil)")
print("not_killed(Anil)")
print("Result: {}")

print("\nEmpty clause {} obtained.")
print("Therefore, contradiction is found.")

if query.lower() == "yes":
    print("Hence, the query is PROVED.")
else:
    print("The query was entered as false.")
