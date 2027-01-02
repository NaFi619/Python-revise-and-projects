height = 125
age = 8
with_adult = True
can_ride = False

can_ride = (height >= 120) and (age >= 10 or with_adult)
print(can_ride)
