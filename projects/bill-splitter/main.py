# Bill splitter
bill = float(input("Bill: "))
tip = float(input("Tip: "))
people = int(input("People: "))

tip_percentage = tip / 100
balance = bill * tip_percentage
actual_balance = balance + bill
split = actual_balance / people

print(f"Bill: {bill:.2f}")
print(f"Tip: {balance:.2f}")
print(f"Total: {actual_balance:.2f}")
print(f"Split by {people} people")
print(f"Each pays: {split:.2f}")
