# Bill splitter
bill = float(input("Bill: "))
tip = float(input("Tip: "))
tip_percentage = tip / 100
blanace = bill * tip_percentage
split = balance / 4

print(f'bill of {bill}, a {tip}% tip and 4 people.')
