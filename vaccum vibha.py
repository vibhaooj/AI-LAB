# Vacuum Cleaner Agent

A = input("Enter status of Room A (clean/dirty): ").lower()
B = input("Enter status of Room B (clean/dirty): ").lower()
position = input("Enter vacuum position (A/B): ").upper()

print("\nInitial State:")
print("Room A =", A)
print("Room B =", B)
print("Vacuum Position =", position)

if position == "A":
    if A == "dirty":
        print("Room A is dirty -> Suck")
        A = "clean"

    if B == "dirty":
        print("Move Right to Room B")
        position = "B"
        print("Room B is dirty -> Suck")
        B = "clean"

elif position == "B":
    if B == "dirty":
        print("Room B is dirty -> Suck")
        B = "clean"

    if A == "dirty":
        print("Move Left to Room A")
        position = "A"
        print("Room A is dirty -> Suck")
        A = "clean"

print("\nFinal State:")
print("Room A =", A)
print("Room B =", B)
print("Vacuum Position =", position)

if A == "clean" and B == "clean":
    print("Both rooms are clean.")
