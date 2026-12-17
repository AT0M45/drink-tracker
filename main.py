
import tkinter as tk
from tkinter import messagebox


# Vytvoreni hlavniho okna
okno = tk.Tk()

# Nastaveni okna
okno.title("Drink Tracker")
okno.geometry("700x500")
okno.minsize(500, 300)
okno.configure(bg="#F4F6F8")


# Funkce pro tlacitko
def pokracovat():
    messagebox.showinfo("DrinkTracker", "Vitej v aplikaci DrinkTracker!")


# Hlavni nadpis
nadpis = tk.Label(
    okno,
    text="DrinkTracker",
    font=("Arial", 26, "bold"),
    bg="#F4F6F8",
    fg="#263445"
)
nadpis.pack(pady=(70, 10))


# Uvodni text
uvodni_text = tk.Label(
    okno,
    text="Evidence napoju a statistiky vecera",
    font=("Arial", 12),
    bg="#F4F6F8",
    fg="#657786"
)
uvodni_text.pack(pady=10)


# Tlacitko pro pokracovani
tlacitko = tk.Button(
    okno,
    text="Pokracovat",
    font=("Arial", 12),
    bg="#4A90D9",
    fg="white",
    activebackground="#357ABD",
    activeforeground="white",
    relief="flat",
    padx=25,
    pady=10,
    command=pokracovat
)
tlacitko.pack(pady=35)


# Spusteni hlavni smycky programu
okno.mainloop()
