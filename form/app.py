import tkinter as tk
from tkinter import messagebox

def submit_form():
    imie = imie_var.get()
    email = email_var.get()
    wiek = wiek_var.get()
    sport = "Tak" if sport_var.get() else "Nie"
    ksiazki = "Tak" if ksiazki_var.get() else "Nie"
    uwagi = uwagi_text.get("1.0", tk.END).strip()

    dane = f"""
Imię: {imie}
Email: {email}
Kategoria wiekowa: {wiek}
Zainteresowania:
 - Sport: {sport}
 - Książki: {ksiazki}
Uwagi: {uwagi if uwagi else "(brak)"}
"""
    messagebox.showinfo("Dane z formularza", dane)

root = tk.Tk()
root.title("Formularz Rejestracyjny")
root.geometry("400x400")
root.resizable(False, False)

imie_var = tk.StringVar()
email_var = tk.StringVar()
wiek_var = tk.StringVar()
sport_var = tk.IntVar()
ksiazki_var = tk.IntVar()

tk.Label(root, text="Imię:").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=imie_var, width=30).grid(row=0, column=1, pady=5)

tk.Label(root, text="Email:").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(root, textvariable=email_var, width=30).grid(row=1, column=1, pady=5)

tk.Label(root, text="Wiek (Kategoria):").grid(row=2, column=0, padx=10, pady=5)
wiek_frame = tk.Frame(root)
wiek_frame.grid(row=2, column=1, pady=5)

for text in ["18-30", "31-50", "50+"]:
    tk.Radiobutton(wiek_frame, text=text, variable=wiek_var, value=text).pack(side="left")

tk.Label(root, text="Zainteresowania:").grid(row=3, column=0, padx=10, pady=5)
zainteresowania_frame = tk.Frame(root)
zainteresowania_frame.grid(row=3, column=1, pady=5)

tk.Checkbutton(zainteresowania_frame, text="Sport", variable=sport_var).pack(side="left")
tk.Checkbutton(zainteresowania_frame, text="Książki", variable=ksiazki_var).pack(side="left")

tk.Label(root, text="Uwagi:").grid(row=4, column=0, padx=10, pady=5)
uwagi_text = tk.Text(root, height=4, width=30)
uwagi_text.grid(row=4, column=1, pady=5)

tk.Button(root, text="Zarejestruj", command=submit_form).grid(row=5, column=0, columnspan=2, pady=15)

root.mainloop()
