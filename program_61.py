
def calculate_interest(metal, purity, amount, tenure):
    rates = {
        "gold": {18: 10, 22: 8, 24: 7},
        "silver": {925: 12, 950: 11, 999: 10},
        "platinum": {900: 9, 950: 8, 999: 7}
    }

    metal = metal.lower()

    if metal not in rates:
        raise ValueError("Invalid metal type.")

    if purity not in rates[metal]:
        raise ValueError("Invalid purity for selected metal.")

    rate = rates[metal][purity]
    interest = amount * rate * tenure / 100

    return interest


try:
    metal = input("Enter metal (Gold/Silver/Platinum): ")
    purity = int(input("Enter purity: "))
    amount = float(input("Enter loan amount: "))
    tenure = int(input("Enter tenure in years: "))

    interest = calculate_interest(metal, purity, amount, tenure)

except TypeError as e:
    print("Missing argument:", e)

except ValueError as e:
    print("Error:", e)

else:
    print("Interest Amount:", interest)

finally:
    print("Loan processing completed.")
