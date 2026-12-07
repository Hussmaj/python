# Tip kalkulator

def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    trimmet = d.lstrip("$")
    pris = float(trimmet)
    round(pris, 1)
    return pris


def percent_to_float(p):
    prosent = float(p) / 100
    return prosent

main()
