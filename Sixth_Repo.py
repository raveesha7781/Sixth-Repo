# Dice roll
import random
def dice_roll () :
    return random.randint(1,6)
roll = 0
while roll != 6 :
    roll = dice_roll()
    print ('Dice rolled : ',roll)

# Modified
import random
def dice_roll (sides) :
    return random.randint(1 , sides)
sides = int(input("Enter the number of sides on the dice: "))
roll = 0
while roll != 6 :
    roll = dice_roll(sides)
    print ('Dice rolled : ',roll)

# Gasoline
def gallons_to_liters(gallons):
    liters = gallons * 3.785
    return liters
gallons = float(input("Enter gallons: "))
while gallons >= 0:
    liters = gallons_to_liters(gallons)
    print("Liters:", liters)
    gallons = float(input("Enter gallons: "))
else :
    print('stopped')

# List
def list(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total
# Main program
my_list = [10,20,30,40,50,60,70,80]
result = list(my_list)
print("Sum of the list:", result)

# Remove numbers
def remove_uneven_numbers(numbers):
    new_list = []
    for num in numbers:
        if num % 2 == 0:
            new_list.append(num)
    return new_list
# Main program
original_list = [1, 2, 3, 4, 5, 6, 7, 8]
filtered_list = remove_uneven_numbers(original_list)
print("Original list:", original_list)
print("List without uneven numbers:", filtered_list)

# Pizza
import math
def pizza_unit_price(diameter_cm, price):
    radius_cm = diameter_cm / 2
    area_cm2 = math.pi * radius_cm * radius_cm
    area_m2 = area_cm2 / 10000
    unit_price = price / area_m2
    return unit_price