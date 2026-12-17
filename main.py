
import tkinter as tk
from tkinter import messagebox
import os


# ==========================================
# ZAKLADNI NASTAVENI APLIKACE
# ==========================================

okno = tk.Tk()

okno.title("Drink Tracker")
okno.geometry("700x500")
okno.minsize(500, 400)
okno.configure(bg="#F4F6F8")


# Barvy aplikace
BARVA_POZADI = "#F4F6F8"
BARVA_TEXTU = "#263445"
BARVA_DOPLNKU = "#657786"
BARVA_TLACITKA = "#4A90D9"


# Cesta k souboru s uzivateli
CESTA_UZIVATELE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data",
    "users.txt"
)


# ==========================================
# PRACE S UZIVATELI
# ==========================================

# Nacteni uzivatelu ze souboru
def nacti_uzivatele():

    # Vytvoreni slozky data, pokud neexistuje
    os.makedirs(os.path.dirname(CESTA_UZIVATELE), exist_ok=True)

    if not os.path.exists(CESTA_UZIVATELE):
        return []

    with open(CESTA_UZIVATELE, "r", encoding="utf-8") as soubor:
        uzivatele = soubor.readlines()

    # Odstraneni prazdnych radku a prebytecnych mezer
    uzivatele = [
        jmeno.strip()
        for jmeno in uzivatele
        if jmeno.strip()
    ]

    return uzivatele


# Pridani noveho uzivatele
def pridej_uzivatele(jmeno):

    jmeno = jmeno.strip()

    # Kontrola prazdneho jmena
    if not jmeno:
        return False, "Zadej jmeno uzivatele."

    # Nacteni aktualnich uzivatelu
    uzivatele = nacti_uzivatele()

    # Kontrola duplicit
    for uzivatel in uzivatele:
        if uzivatel.casefold() == jmeno.casefold():
            return False, "Tento uzivatel uz existuje."

    # Zapis noveho uzivatele do souboru
    with open(CESTA_UZIVATELE, "a", encoding="utf-8") as soubor:
        soubor.write(jmeno + "\n")

    return True, "Uzivatel byl uspesne pridan."


# ==========================================
# POMOCNA FUNKCE PRO ZMENU OBRAZOVKY
# ==========================================

def vymaz_obrazovku():

    # Odstraneni vsech prvku aktualni obrazovky
    for prvek in okno.winfo_children():
        prvek.destroy()


# ==========================================
# UVODNI OBRAZOVKA
# ==========================================

def zobraz_uvodni_obrazovku():

    # Vymazani predchozi obrazovky
    vymaz_obrazovku()

    # Hlavni nadpis
    nadpis = tk.Label(
        okno,
        text="DrinkTracker",
        font=("Arial", 26, "bold"),
        bg=BARVA_POZADI,
        fg=BARVA_TEXTU
    )
    nadpis.pack(pady=(90, 10))

    # Uvodni text
    uvodni_text = tk.Label(
        okno,
        text="Evidence napoju a statistiky vecera",
        font=("Arial", 12),
        bg=BARVA_POZADI,
        fg=BARVA_DOPLNKU
    )
    uvodni_text.pack(pady=10)

    # Tlacitko pro pokracovani
    tlacitko = tk.Button(
        okno,
        text="Pokracovat",
        font=("Arial", 12),
        bg=BARVA_TLACITKA,
        fg="white",
        activebackground="#357ABD",
        activeforeground="white",
        relief="flat",
        padx=25,
        pady=10,
        command=zobraz_vyber_uzivatelu
    )
    tlacitko.pack(pady=35)


# ==========================================
# OBRAZOVKA PRO VYBER UZIVATELU
# ==========================================

def zobraz_vyber_uzivatelu(predchozi_vyber=None):

    # Vymazani predchozi obrazovky
    vymaz_obrazovku()

    # Nadpis obrazovky
    nadpis = tk.Label(
        okno,
        text="Vyber ucastniky vecera",
        font=("Arial", 24, "bold"),
        bg=BARVA_POZADI,
        fg=BARVA_TEXTU
    )
    nadpis.pack(pady=(30, 10))

    # Doplnkovy text
    popisek = tk.Label(
        okno,
        text="Zaskrtni vsechny ucastniky dnesniho vecera.",
        font=("Arial", 11),
        bg=BARVA_POZADI,
        fg=BARVA_DOPLNKU
    )
    popisek.pack(pady=5)

    # Nacteni uzivatelu
    uzivatele = nacti_uzivatele()

    # Seznam vybranych uzivatelu
    vybrani_uzivatele = []

    # Ramecek pro checkboxy
    ramecek = tk.Frame(
        okno,
        bg=BARVA_POZADI
    )
    ramecek.pack(pady=10)

    # Kontrola, jestli existuji nejaci uzivatele
    if not uzivatele:

        prazdny_text = tk.Label(
            ramecek,
            text="Zatim nebyl pridan zadny uzivatel.",
            font=("Arial", 11),
            bg=BARVA_POZADI,
            fg=BARVA_DOPLNKU
        )
        prazdny_text.pack(pady=10)

    # Vytvoreni checkboxu pro kazdeho uzivatele
    for uzivatel in uzivatele:

        vybrany = tk.BooleanVar()

        # Zachovani predchoziho vyberu
        if predchozi_vyber and uzivatel in predchozi_vyber:
            vybrany.set(True)

        checkbox = tk.Checkbutton(
            ramecek,
            text=uzivatel,
            variable=vybrany,
            font=("Arial", 12),
            bg=BARVA_POZADI,
            fg=BARVA_TEXTU,
            activebackground=BARVA_POZADI
        )
        checkbox.pack(anchor="w")

        vybrani_uzivatele.append((uzivatel, vybrany))

    # Policko pro zadani noveho jmena
    vstup_jmena = tk.Entry(
        okno,
        font=("Arial", 12),
        width=25
    )
    vstup_jmena.pack(pady=10)

    # Funkce pro pridani uzivatele z obrazovky
    def pridat_z_obrazovky():

        jmeno = vstup_jmena.get()

        uspech, zprava = pridej_uzivatele(jmeno)

        if uspech:

            # Zjisteni aktualne vybranych uzivatelu
            aktualni_vyber = []

            for uzivatel, promenna in vybrani_uzivatele:
                if promenna.get():
                    aktualni_vyber.append(uzivatel)

            # Pridani noveho uzivatele do vyberu
            aktualni_vyber.append(jmeno.strip())

            messagebox.showinfo("DrinkTracker", zprava)

            # Obnoveni obrazovky
            zobraz_vyber_uzivatelu(aktualni_vyber)

        else:
            messagebox.showwarning("Upozorneni", zprava)

    # Tlacitko pro pridani uzivatele
    tlacitko_pridat = tk.Button(
        okno,
        text="Pridat uzivatele",
        font=("Arial", 11),
        command=pridat_z_obrazovky
    )
    tlacitko_pridat.pack(pady=5)

    # Tlacitko pro navrat na uvodni obrazovku
    tlacitko_zpet = tk.Button(
        okno,
        text="Zpet",
        font=("Arial", 10),
        command=zobraz_uvodni_obrazovku
    )
    tlacitko_zpet.pack(pady=5)


# ==========================================
# SPUSTENI APLIKACE
# ==========================================

zobraz_uvodni_obrazovku()

okno.mainloop()
