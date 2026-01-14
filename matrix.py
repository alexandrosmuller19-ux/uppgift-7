# Skapa en 4x4 matris med värden
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]

# Funktion för att visa matrisen
def visa_matris(m):
    """Skriver ut matrisen i ett snyggt format"""
    for rad in m:
        print(rad)
    print()

# Funktion för att uppdatera ett värde i matrisen
def uppdatera_varde(m, rad, kolumn, nytt_varde):
# Uppdaterar värdet på en specifik plats i matrisen
    if 0 <= rad < len(m) and 0 <= kolumn < len(m[0]):
        m[rad][kolumn] = nytt_varde
        print(f"Värde uppdaterat till {nytt_varde} på rad {rad}, kolumn {kolumn}")
    else:
        print("Felaktiga koordinater! Rad eller kolumn ligger utanför matrisen.")

# Visa originalmatrisen
print("Original matris:")
visa_matris(matrix)

# Uppdatera några värden
uppdatera_varde(matrix, 0, 0, 100)  # Uppdatera första cellen
uppdatera_varde(matrix, 2, 3, 200)  # Uppdatera en cell i mitten
uppdatera_varde(matrix, 3, 1, 300)  # Uppdatera en annan cell

# Visa uppdaterad matris
print("Uppdaterad matris:")
visa_matris(matrix)



