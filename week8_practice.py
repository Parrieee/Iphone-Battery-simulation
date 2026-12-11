# week8_practice.py
# Mobile Phone Charging Simulator (planned in Week 8, final version Week 12).
#
# It asks for four inputs: battery capacity, starting level, charging current
# and internal resistance. It prints how much charge is needed, how long the
# phone takes to charge, and how much heat the battery makes while charging.
#
# How it changed:
#   Week 9:  first version, three inputs. No if or while, so wrong input was
#            still used, and text like "two" crashed with a ValueError.
#   Week 10: while loops ask again until each input is valid, and an if/else
#            handles a battery that is already full.
#   Week 11: a fourth input, internal resistance, and the battery heat:
#            power lost = current squared x resistance.
#   Week 12: charging slows down near full. Full current up to 80 %,
#            then half the current from 80 % to 100 %.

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

# 2. Turn the text into numbers (resistance from mOhm to ohms)
capacity = float(capacity_text)
level = float(level_text)
current = float(current_text)
resistance = float(resistance_text) / 1000

# 3. Charge needed in two stages, in amp-hours (Ah)
# stage 1: from the starting level up to 80 %   (nothing if it starts above 80 %)
# stage 2: from 80 % up to 100 %                (or from the starting level if above 80 %)
# max(a, b) gives the bigger of the two numbers.
charge_needed = capacity / 1000 * (100 - level) / 100
stage1_charge = capacity / 1000 * max(0, 80 - level) / 100
stage2_charge = capacity / 1000 * (100 - max(level, 80)) / 100

# 4. Time for each stage: time (hours) = charge / current
# Real batteries slow down near full, so stage 2 uses half the current.
stage2_current = current / 2
stage1_hours = stage1_charge / current
stage2_hours = stage2_charge / stage2_current
time_hours = stage1_hours + stage2_hours
time_minutes = time_hours * 60

# 5. Battery heat: power lost (W) = current squared x resistance,
#    heat energy (J) = power lost x time in seconds, added up for both stages
stage1_power = current ** 2 * resistance
stage2_power = stage2_current ** 2 * resistance
heat_energy = stage1_power * stage1_hours * 3600 + stage2_power * stage2_hours * 3600

# 6. Print the result
print()
if level == 100:
    print("The battery is already full, so no charging is needed.")
else:
    print(f"Charge needed: {charge_needed:.2f} Ah")
    print(f"Estimated charge time: {time_minutes:.1f} min ({time_hours:.2f} h)")
    print(f"  up to 80 %:   {stage1_hours * 60:.1f} min at {current:.1f} A")
    print(f"  80 to 100 %:  {stage2_hours * 60:.1f} min at {stage2_current:.1f} A")
    print(f"Heat made in the battery: {stage1_power:.2f} W, then {stage2_power:.2f} W, "
          f"{heat_energy:.0f} J in total")
