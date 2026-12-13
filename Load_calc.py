kw = float(input("Enter kW: "))
pf = float(input("Enter power factor (e.g. 0.8): "))
kva = kw / pf
print(f"Apparent power: {kva:.2f} kVA")
