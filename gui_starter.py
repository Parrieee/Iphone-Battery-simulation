# gui_starter.py
# A simple first window for my Mobile Phone Charging Simulator.
# It does the same job as week8_practice.py, but with boxes and a button
# instead of input() and print().
# Week 11: a message that says which box is wrong, and a fourth box for
#          internal resistance so the window can show the battery heat.

import tkinter as tk


# This function runs every time the Calculate button is pressed
def calculate():
    # 1. Read the text from the four boxes (like input(), it is always text)
    capacity_text = capacity_box.get()
    level_text = level_box.get()
    current_text = current_box.get()
    resistance_text = resistance_box.get()

    # 2. The same checks as week8_practice.py
    capacity_ok = capacity_text.replace(".", "", 1).isdigit() and 500 <= float(capacity_text) <= 10000
    level_ok = level_text.replace(".", "", 1).isdigit() and 0 <= float(level_text) <= 100
    current_ok = current_text.replace(".", "", 1).isdigit() and 0 < float(current_text) <= 5
    resistance_ok = resistance_text.replace(".", "", 1).isdigit() and 20 <= float(resistance_text) <= 300

    # 3. If a box is wrong, say which one and stop here
    if not capacity_ok:
        answer.config(text="Capacity must be a number from 500 to 10000 mAh.")
        return
    if not level_ok:
        answer.config(text="Level must be a number from 0 to 100 %.")
        return
    if not current_ok:
        answer.config(text="Current must be a number above 0 and up to 5 A.")
        return
    if not resistance_ok:
        answer.config(text="Resistance must be a number from 20 to 300 mOhm.")
        return

    # 4. The same calculation as week8_practice.py
    capacity = float(capacity_text)
    level = float(level_text)
    current = float(current_text)
    resistance = float(resistance_text) / 1000
    charge_needed = capacity / 1000 * (100 - level) / 100
    time_hours = charge_needed / current
    heat_power = current ** 2 * resistance
    heat_energy = heat_power * time_hours * 3600

    # 5. Show the answer in the window (\n starts a new line)
    if level == 100:
        answer.config(text="The battery is already full.")
    else:
        answer.config(text=f"Charge time: {time_hours * 60:.1f} min\n"
                           f"Heat: {heat_power:.2f} W, {heat_energy:.0f} J in total")


# Make the window
window = tk.Tk()
window.title("Phone Charging Simulator")

# Each Label is a piece of text, each Entry is a box to type in.
# .pack() puts each one under the one before.
tk.Label(window, text="Battery capacity (mAh, 500 to 10000)").pack(pady=(10, 0))
capacity_box = tk.Entry(window)
capacity_box.pack()

tk.Label(window, text="Starting level (%, 0 to 100)").pack(pady=(10, 0))
level_box = tk.Entry(window)
level_box.pack()

tk.Label(window, text="Charging current (A, above 0 and up to 5)").pack(pady=(10, 0))
current_box = tk.Entry(window)
current_box.pack()

tk.Label(window, text="Internal resistance (mOhm, 20 to 300)").pack(pady=(10, 0))
resistance_box = tk.Entry(window)
resistance_box.pack()

tk.Button(window, text="Calculate", command=calculate).pack(pady=10)

answer = tk.Label(window, text="")
answer.pack(padx=20, pady=(0, 10))

# Keep the window open and wait for the user
window.mainloop()
