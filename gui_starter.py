# gui_starter.py
# A simple window for my Mobile Phone Charging Simulator (final version Week 12).
# It does the same job as week8_practice.py, but with boxes and a button
# instead of input() and print().
#
# How it changed:
#   Week 10: first version, three boxes, one general error message.
#   Week 11: a message that says which box is wrong, and a fourth box for
#            internal resistance so the window can show the battery heat.
#   Week 12: charging slows down near full, the same as week8_practice.py.
#   Extra:   a phone background. The boxes and the button sit on a drawn
#            phone screen instead of a plain window.

import tkinter as tk

# Colours for the drawn phone
BACKGROUND = "#e9ecef"   # around the phone
PHONE = "#22262b"        # the phone body
BUTTONS = "#3a4047"      # the side buttons
SCREEN = "#f6f7f5"       # the phone screen
TEXT = "#16191d"         # text on the screen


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

    # 4. The same calculation as week8_practice.py:
    #    full current up to 80 %, then half the current from 80 % to 100 %
    capacity = float(capacity_text)
    level = float(level_text)
    current = float(current_text)
    resistance = float(resistance_text) / 1000

    stage1_charge = capacity / 1000 * max(0, 80 - level) / 100
    stage2_charge = capacity / 1000 * (100 - max(level, 80)) / 100
    stage2_current = current / 2
    stage1_hours = stage1_charge / current
    stage2_hours = stage2_charge / stage2_current
    time_hours = stage1_hours + stage2_hours

    stage1_power = current ** 2 * resistance
    stage2_power = stage2_current ** 2 * resistance
    heat_energy = stage1_power * stage1_hours * 3600 + stage2_power * stage2_hours * 3600

    # 5. Show the answer in the window (\n starts a new line)
    if level == 100:
        answer.config(text="The battery is already full.")
    else:
        answer.config(text=f"Charge time: {time_hours * 60:.1f} min\n"
                           f"({stage1_hours * 60:.1f} min up to 80 %, {stage2_hours * 60:.1f} min after)\n"
                           f"Heat: {heat_energy:.0f} J in total")


# Draw a rectangle with curved corners.
# r is how round the corners are. smooth=True bends the lines into curves.
def rounded_rectangle(canvas, x1, y1, x2, y2, r, colour):
    points = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
              x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
              x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    canvas.create_polygon(points, smooth=True, fill=colour)


# Make the window
window = tk.Tk()
window.title("Phone Charging Simulator")
window.resizable(False, False)

# A Canvas is a drawing area. (0, 0) is the top-left corner and y goes down.
canvas = tk.Canvas(window, width=380, height=720, bg=BACKGROUND, highlightthickness=0)
canvas.pack()

# Draw the phone: side buttons first, so the body covers half of them
canvas.create_rectangle(14, 150, 24, 190, fill=BUTTONS, outline="")    # action button
canvas.create_rectangle(14, 215, 24, 275, fill=BUTTONS, outline="")    # volume up
canvas.create_rectangle(14, 290, 24, 350, fill=BUTTONS, outline="")    # volume down
canvas.create_rectangle(356, 240, 366, 330, fill=BUTTONS, outline="")  # power button
rounded_rectangle(canvas, 20, 10, 360, 710, 55, PHONE)                 # phone body
rounded_rectangle(canvas, 34, 24, 346, 696, 42, SCREEN)                # screen
rounded_rectangle(canvas, 145, 38, 235, 66, 14, "black")               # Dynamic Island

# Status bar: time on the left, a small battery on the right
canvas.create_text(80, 52, text="9:41", fill=TEXT, font=("Arial", 13, "bold"))
canvas.create_rectangle(290, 45, 316, 59, outline=TEXT, width=2)       # battery outline
canvas.create_rectangle(317, 49, 320, 55, fill=TEXT, outline="")       # battery tip
canvas.create_rectangle(293, 48, 310, 56, fill=TEXT, outline="")       # battery level

# Title and home bar
canvas.create_text(190, 110, text="Charging Simulator", fill=TEXT, font=("Arial", 18, "bold"))
canvas.create_line(140, 680, 240, 680, width=5, fill=TEXT, capstyle="round")

# Each Label is a piece of text, each Entry is a box to type in.
# canvas.create_window(x, y, window=...) puts a widget on the screen at (x, y).
# The labels use the SCREEN colour as their background so they blend in.
capacity_box = tk.Entry(window, width=22)
level_box = tk.Entry(window, width=22)
current_box = tk.Entry(window, width=22)
resistance_box = tk.Entry(window, width=22)

rows = [("Battery capacity (mAh, 500 to 10000)", capacity_box),
        ("Starting level (%, 0 to 100)", level_box),
        ("Charging current (A, above 0 and up to 5)", current_box),
        ("Internal resistance (mOhm, 20 to 300)", resistance_box)]

y = 165
for text, box in rows:
    label = tk.Label(window, text=text, bg=SCREEN, fg=TEXT)
    canvas.create_window(190, y, window=label)
    canvas.create_window(190, y + 26, window=box)
    y = y + 68

button = tk.Button(window, text="Calculate", command=calculate)
canvas.create_window(190, y + 10, window=button)

# wraplength keeps long messages inside the screen
answer = tk.Label(window, text="", bg=SCREEN, fg=TEXT, wraplength=270, justify="center")
canvas.create_window(190, y + 80, window=answer)

# Keep the window open and wait for the user
window.mainloop()
