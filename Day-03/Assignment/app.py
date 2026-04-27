income = float(input("Enter annual income in BDT: "))
dependents = int(input("Enter number of dependents: "))

if income < 300000:
    tax_rate = 0
elif income <= 500000:
    tax_rate = 0.10
elif income <= 1000000:
    tax_rate = 0.15
else:
    tax_rate = 0.25

gross_tax = income * tax_rate

if dependents > 2:
    reduction = gross_tax * 0.05
else:
    reduction = 0

final_tax = gross_tax - reduction
net_income = income - final_tax

print("\n" + "=" * 45)
print(f"{'TAX CALCULATION BREAKDOWN':^45}")
print("=" * 45)
print(f"{'Annual Income:':<25} {income:>15,.2f} BDT")
print(f"{'Tax Rate:':<25} {tax_rate * 100:>14.0f}%")
print(f"{'Gross Tax:':<25} {gross_tax:>15,.2f} BDT")
print(f"{'Dependents:':<25} {dependents:>15}")
print(f"{'Extra Reduction:':<25} {reduction:>15,.2f} BDT")
print("-" * 45)
print(f"{'Final Tax Payable:':<25} {final_tax:>15,.2f} BDT")
print(f"{'Net Income After Tax:':<25} {net_income:>15,.2f} BDT")
print("=" * 45)