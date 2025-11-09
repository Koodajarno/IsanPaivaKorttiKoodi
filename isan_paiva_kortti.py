import tkinter as tk

def paina_nappia():
    if state["n"] == 0:
        label.config(text="Maailman")

    if state["n"] == 1:
        label1.config(text="Paras")

    if state["n"] == 2:
        label2.config(text="I")
        
    if state["n"] == 3:
        label3.config(text="S")
        
    if state["n"] == 4:
        label4.config(text="K")
        
    if state["n"] == 5:
        label5.config(text="A")
        
    if state["n"] == 6:
        label6.config(text="H")
        
    if state["n"] == 7:
        label7.config(text="V")
        
    if state["n"] == 8:
        label8.config(text="I")
        
    if state["n"] == 9:
        label9.config(text="N")
        
    if state["n"] == 10:
        label10.config(text="J")
        
    if state["n"] == 11:
        label11.config(text="U")
        
    if state["n"] == 12:
        label12.config(text="O")
        
    if state["n"] == 13:
        label13.config(text="J")
        
    if state["n"] == 14:
        label14.config(text="A")
        
    if state["n"] == 15:
        label15.config(text="Kahvin juoja")
        
    if state["n"] == 16:
        label16.config(text="Ja Isä!")
        

    state["n"] += 1

root = tk.Tk()
root.title("Älä kiinnitä huomiota nimeen.")

label = tk.Label(root, text="")
label.pack()

label1 = tk.Label(root, text="") # pars
label1.pack()

label2 = tk.Label(root, text="") # i
label2.pack()

label3 = tk.Label(root, text="") # s
label3.pack()

label4 = tk.Label(root, text="") # k
label4.pack()

label5 = tk.Label(root, text="") # a
label5.pack()

label6 = tk.Label(root, text="")
label6.pack()

label7 = tk.Label(root, text="")
label7.pack()

label8 = tk.Label(root, text="")
label8.pack()

label9 = tk.Label(root, text="")
label9.pack()

label10 = tk.Label(root, text="")
label10.pack()

label11 = tk.Label(root, text="")
label11.pack()

label12 = tk.Label(root, text="")
label12.pack()

label13 = tk.Label(root, text="")
label13.pack()

label14 = tk.Label(root, text="")
label14.pack()

label15 = tk.Label(root, text="")
label15.pack()

label16 = tk.Label(root, text="")
label16.pack()


state = {"n": 0}

button = tk.Button(root, text="Paina minua", command=paina_nappia)
button.pack()

root.mainloop()