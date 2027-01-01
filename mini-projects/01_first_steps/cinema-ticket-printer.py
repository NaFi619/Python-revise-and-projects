title = "THE PYTHON RETURNS"
seat = "F12"
price = 8.5

border = "=" * 30
line1 = "ADMIT ONE".center(26)
line2 = title.center(26)
line3 = f"Seat: {seat}".ljust(26)
line4 = f"Price: {price:.2f}".ljust(26)

print(border)
print(f"| {line1} |")
print(f"| {line2} |")
print(f"| {line3} |")
print(f"| {line4} |")
print(border)
