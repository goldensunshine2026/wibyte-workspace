import tkinter as tk
import random

window = tk.Tk()
window.title("Minesweeper")
window.geometry("400x400")


Nrows = 9
Ncols = 9

for kk in range(Nrows):
  buttons.append([])
  for jj in range(Ncols):
    b = tk.Button(command = lambda r=kk, c=jj : clickOn(r, c))
    b.grid(row=kk, column = jj)
    b["width"] = 2
    b["font"] = 40
    b['text'] = ' '
    buttons[kk].append(b)



  


  
 

