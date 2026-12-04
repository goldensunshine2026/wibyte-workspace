import tkinter as tk
import random

window = tk.Tk()
window.title("Minesweeper")
window.geometry("400x400")


Nrows = 9
Ncols = 9
Nmines=10

buttons=[]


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



def display_field():
  for(kk)in range(Nrows):
    print(field[kk])

field=[[0 for in range(Ncols)] for in range(Nrows)]
locations_all=[x for x in range(Ncols*Nrows)]
locations= random.sample(locations_all,Nmines)


for location in locations:
  loc_xy = divmod(location, Ncols)
  field[loc_xy[0]][loc_xy[1]] = 9; 



for kk in range(Nrows):
  buttons.append([])
  for jj in range(Ncols):
    b = tk.Button(command = lambda r=kk, c=jj : clickOn(r, c))
    b.grid(row=kk, column = jj)
    b["width"] = 2
    b["font"] = 40
    b['text'] = ' '
    buttons[kk].append(b)



  


  
 

nner():
  count = 0
  for r in range(Nrows):
    for c in range(Ncols):
      if buttons[r][c]["state"] == "disabled":
        count = count + 1    

  if count == Nrows*Ncols-Nmines:
    return True


def OpenUp(r, c):

  # Notice the function is first called on an empty cell, 
  # but on recursion this may be called by non-empty cells also 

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
    buttons[r][c].config(disabledforeground=colors[field[r][c]])
    

  
  

buttons = []

# Create a Nrows x Ncols grid of buttons
for kk in range(Nrows):
  buttons.append([])
  for jj in range(Ncols):
    b = tk.Button(command = lambda r=kk, c=jj : clickOn(r, c))