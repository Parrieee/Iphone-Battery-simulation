# week8_practice.py
# My Mobile Phone Charging Simulator (planned in Week 8).
#
# It asks for three inputs and prints one estimated charge time.
#
# Week 9: first version. No if or while, so wrong input was still used,
#         and text like "two" crashed with a ValueError.
# Week 10: while loops ask again until each input is valid,
#          and an if/else handles a battery that is already full.
# Week 11: a fourth input, internal resistance, and the battery heat
#          while charging: power lost = current squared x resistance.

print("Mobile Phone Charging Simulator")
print("-------------------------------")

# 1. Ask for each input until it is valid (input() always gives back text)
# replace(".", "", 1) lets one decimal point through, so "2.0" counts as a number.
# "and" stops at the first False, so float() is never run on text like "two".
capacity_text = input("Battery capacity (mAh, 500 to 10000): ")
while not (capacity_text.replace(".", "", 1).isdigit() and 500 <= float(capacity_text) <= 10000):
    print("Not valid. Please type a number from 500 to 10000.")
    capacity_text = input("Battery capacity (mAh, 500 to 10000): ")

level_text = input("Starting battery level (%, 0 to 100): ")
while not (level_text.replace(".", "", 1).isdigit() and 0 <= float(level_text) <= 100):
    print("Not valid. Please type a number from 0 to 100.")
    level_text = input("Starting battery level (%, 0 to 100): ")

current_text = input("Charging current (A, above 0 and up to 5): ")
while not (current_text.replace(".", "", 1).isdigit() and 0 < float(current_text) <= 5):
    print("Not valid. Please type a number above 0 and up to 5.")
    current_text = input("Charging current (A, above 0 and up to 5): ")

resistance_text = input("Internal resistance (mOhm, 20 to 300): ")
while not (resistance_text.replace(".", "", 1).isdigit() and 20 <= float(resistance_text) <= 300):
    print("Not valid. Please type a number from 20 to 300.")
    resistance_text = input("Internal resistance (mOhm, 20 to 300): ")

print()
print("All inputs are valid.")

# 2. Calculate the charge time
# charge needed (Ah) = capacity / 1000 x (100 - level) / 100
# time (hours)       = charge needed / current
capacity = float(capacity_text)
level = float(level_text)
current = float(current_text)

charge_needed = capacity / 1000 * (100 - level) / 100
time_hours = charge_needed / current
time_minutes = time_hours * 60

# 3. Battery heat while charging
# power lost (W)  = current squared x resistance (in ohms, so mOhm / 1000)
# heat energy (J) = power lost x time in seconds
resistance = float(resistance_text) / 1000
heat_power = current ** 2 * resistance
heat_energy = heat_power * time_hours * 3600

# 4. Print the result
print()
if level == 100:
    print("The battery is already full, so no charging is needed.")
else:
    print(f"Charge needed: {charge_needed:.2f} Ah")
    print(f"Estimated charge time: {time_minutes:.1f} min ({time_hours:.2f} h)")
    print(f"Heat made in the battery: {heat_power:.2f} W, {heat_energy:.0f} J in total")
