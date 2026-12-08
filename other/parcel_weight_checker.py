weights = []
overweight_count = 0
total = 0
average = 0

for x in range(10):
    temp_weight = float(input(f"({x+1}) Enter a parcel weight in kg: "))

    while temp_weight <= 0:
        temp_weight = float(input(f"({x+1}) Invalid! Enter a parcel weight in kg: "))

    weights.append(temp_weight)

    if temp_weight > 20:
        overweight_count += 1

    total += temp_weight

average = (total / 10)

print(f"\nThere are {overweight_count} overweight parcels ")
print(f"They have a total weight of {total:.1f}kg ")
print(f"The average weight is {average:.1f}kg ")
    
