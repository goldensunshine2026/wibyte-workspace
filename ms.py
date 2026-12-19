import tkinter as tk
import random

window = tk.Tk()
window.title("Minesweeper")
window.geometry("400x450")


Nrows = 9
Ncols = 9

# Timer variables
time_taken = 0
timer_running = False
game_started = False


# Timer function
def update_timer():
    global time_taken

    if timer_running:
        time_taken += 1
        timer_label.config(
            text="Time Taken: " + str(time_taken) + " seconds"
        )
        window.after(1000, update_timer)


# Start button function
def start_game():
    global time_taken, timer_running, game_started

    if not game_started:
        time_taken = 0
        timer_running = True
        game_started = True

        timer_label.config(text="Time Taken: 0 seconds")
        start_button.config(state="disabled")

        update_timer()


def find_neighbors(r0, c0):
    nn = []
    temp_c = [c0-1, c0, c0+1]
    temp_r = [r0-1, r0, r0+1]

    temp_c = [x for x in temp_c if x > -1 and x < Ncols]
    temp_r = [x for x in temp_r if x > -1 and x < Nrows]

    for r in temp_r:
        for c in temp_c:
            nn.append((r, c))

    nn.remove((r0, c0))
    return nn


colors = [
    'white', 'blue', 'green', 'red',
    'dark blue', 'brown', 'cyan', 'black', 'gray'
]


def clickOn(r, c):

    global timer_running, game_started

    # Start timer when first cell is clicked
    if not game_started:
        start_game()

    if field[r][c] == 9:

        # Mine
        timer_running = False

        for kk in range(0, Nrows):
            for jj in range(Ncols):

                buttons[kk][jj]['state'] = 'disabled'
                buttons[kk][jj].config(relief=tk.SUNKEN)

                if field[kk][jj] == 9:
                    buttons[kk][jj]["text"] = "*"
                    buttons[kk][jj].config(
                        background='red',
                        disabledforeground='black'
                    )

    elif field[r][c] != 0:

        buttons[r][c]['state'] = 'disabled'
        buttons[r][c].config(relief=tk.SUNKEN)

        buttons[r][c]["text"] = str(field[r][c])
        buttons[r][c].config(
            disabledforeground=colors[field[r][c]]
        )

    else:
        OpenUp(r, c)

    if checkWinner():

        print('Player Won')
        timer_running = False

        for location in locations:

            loc_xy = divmod(location, Ncols)

            buttons[loc_xy[0]][loc_xy[1]]['state'] = 'disabled'
            buttons[loc_xy[0]][loc_xy[1]].config(relief=tk.SUNKEN)
            buttons[loc_xy[0]][loc_xy[1]]["text"] = "*"

            buttons[loc_xy[0]][loc_xy[1]].config(
                background='green',
                disabledforeground='black'
            )


def checkWinner():

    count = 0

    for r in range(Nrows):
        for c in range(Ncols):

            if buttons[r][c]["state"] == "disabled":
                count = count + 1

    if count == Nrows*Ncols-Nmines:
        return True

    return False


def OpenUp(r, c):

    if buttons[r][c]["state"] == "disabled":
        return

    buttons[r][c]['state'] = 'disabled'
    buttons[r][c].config(relief=tk.SUNKEN)

    if field[r][c] == 0:

        nn = find_neighbors(r, c)

        for neighbors in nn:
            OpenUp(neighbors[0], neighbors[1])

    else:

        # A non-empty cell
        buttons[r][c]['text'] = str(field[r][c])

        buttons[r][c].config(
            disabledforeground=colors[field[r][c]]
        )


buttons = []

# Create a Nrows x Ncols grid of buttons
for kk in range(Nrows):

    buttons.append([])

    for jj in range(Ncols):

        b = tk.Button(
            command=lambda r=kk, c=jj: clickOn(r, c)
        )

        b.grid(row=kk, column=jj)
        b["width"] = 2
        b["font"] = 40
        b['text'] = ' '

        buttons[kk].append(b)


# Timer label
timer_label = tk.Label(
    window,
    text="Time Taken: 0 seconds",
    font=("Arial", 12, "bold")
)

timer_label.grid(
    row=Nrows,
    column=0,
    columnspan=Ncols,
    pady=5
)


# Start button
start_button = tk.Button(
    window,
    text="START",
    font=("Arial", 12, "bold"),
    command=start_game
)

start_button.grid(
    row=Nrows+1,
    column=0,
    columnspan=Ncols,
    pady=5
)


Nmines = 10

locations_all = [x for x in range(Nrows*Ncols)]
locations = random.sample(locations_all, Nmines)

locations = [53, 62, 28, 38, 52, 25, 39, 64, 2, 69]

# locations = [53, 62, 28, 38, 52, 25, 39, 64, 2, 69]


field = [[0 for _ in range(Ncols)] for _ in range(Nrows)]


# Convert locations to a (x, y) tuple
for location in locations:

    loc_xy = divmod(location, Ncols)

    field[loc_xy[0]][loc_xy[1]] = 9

    # Find neighbors
    nn = find_neighbors(loc_xy[0], loc_xy[1])

    for neighbors in nn:

        if field[neighbors[0]][neighbors[1]] != 9:
            field[neighbors[0]][neighbors[1]] += 1


tk.mainloop()