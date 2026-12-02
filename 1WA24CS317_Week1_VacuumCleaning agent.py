# Vacuum Cleaner Agent

room_A = input("Enter status of Room A (CLEAN/DIRTY): ").upper()
room_B = input("Enter status of Room B (CLEAN/DIRTY): ").upper()
position = input("Enter vacuum position (A/B): ").upper()

if position == "A":

    if room_A == "DIRTY":
        print("SUCK")
        room_A = "CLEAN"

    print("MOVE RIGHT")
    position = "B"

    if room_B == "DIRTY":
        print("SUCK")
        room_B = "CLEAN"

elif position == "B":

    if room_B == "DIRTY":
        print("SUCK")
        room_B = "CLEAN"

    print("MOVE LEFT")
    position = "A"

    if room_A == "DIRTY":
        print("SUCK")
        room_A = "CLEAN"

else:
    print("Invalid vacuum position")

print("\nFinal State:")
print("Room A:", room_A)
print("Room B:", room_B)
print("Vacuum Position:", position)