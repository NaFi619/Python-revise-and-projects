# Bill splitter
bill = float(input("Bill: "))
tip = float(input("Tip: "))
people = int(input("People: "))

tip_percentage = tip / 100
balance = bill * tip_percentage
actual_balance = balance + tip_percentage
split = balance / people

print(f"Bill: {bill:.2f}")
print(f"Add {tip:.0f}% tip: {balance:.2f}")
print(f"Split by {people} people")
print(f"Each pays: {split:.2f}")
