import math


def read_number(prompt, is_pf=False):
    while True:
        try:
            value = input(prompt).strip()

            # Convert Arabic and Persian digits
            value = value.translate(str.maketrans(
                "٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹",
                "01234567890123456789"
            ))

            # Normalize decimal and thousands separators
            value = value.replace("٫", ".")
            value = value.replace("٬", "")
            value = value.replace("−", "-")

            # Support percentage input
            if is_pf and value.endswith(("%", "٪")):
                number = float(value[:-1]) / 100
            else:
                number = float(value)

            if not math.isfinite(number):
                print("Error: Enter a finite number.")
                continue

            if is_pf and not 0 < number <= 1:
                print("Error: Power factor must be > 0 and <= 1.")
                continue

            if not is_pf and number < 0:
                print("Error: Power cannot be negative.")
                continue

            return number

        except ValueError:
            print("Error: Please enter a valid number.")


print("=== Electrical Load Calculator ===")

while True:

    kw = read_number("Enter active power (kW): ")
    pf = read_number("Enter power factor: ", is_pf=True)

    kva = kw / pf

    print(f"Active Power   : {kw:.2f} kW")
    print(f"Power Factor   : {pf:.4f}")
    print(f"Apparent Power : {kva:.2f} kVA")

    again = input("Calculate again? (y/n): ").strip().lower()

    if again not in ("y", "yes", "نعم"):
        print("Program closed.")
        break
