import pandas as pd
import os
import sys
import subprocess
import tkinter as tk
from tkinter import ttk

#Ressourcen fürs Interface und Paths
target_ordner = os.path.dirname(os.path.abspath(__file__))
script1_path = os.path.join(target_ordner, "Data Gathering and API.py")
staedte_path = os.path.join(target_ordner, "staedte.csv")
wetter_path = os.path.join(target_ordner, "wetter.csv")


#Window References Start Settings
staedte_fenster = None
wetter_fenster = None


#Status Helper
def status_setzen(nachricht):
    canvas.itemconfig(status_shadow, text=nachricht)
    canvas.itemconfig(status_text, text=nachricht)


#Let's run the pipeline
def pipeline_starten(event=None):
    stadt = stadt_entry.get().strip()

    if stadt == "":
        status_setzen("Let's choose a city!")
        return

    status_setzen(f"Pipeline läuft für:  '{stadt.capitalize()}'...")
    root.update()

    ergebnis = subprocess.run(
        [sys.executable, script1_path],
        input=f"{stadt}\nexit\n",
        text=True,
        capture_output=True,
        encoding="utf-8",
        errors="replace"
    )

    print(ergebnis.stdout)
    if ergebnis.stderr:
        print(ergebnis.stderr)

    ausgabe_text = ergebnis.stdout.lower()

    if "already logged" in ausgabe_text:
        status_setzen(f"{stadt.capitalize()} ist bereits in staedte.csv vorhanden.")
    elif "something went wrong" in ausgabe_text:
        status_setzen(f"Fehler: Koordinaten für '{stadt.capitalize()}' nicht gefunden.")
    elif ergebnis.returncode == 0:
        status_setzen(f"Fertig: {stadt.capitalize()} (Städte & Wetter gespeichert).")
        stadt_entry.delete(0, tk.END)
        if staedte_fenster is not None and staedte_fenster.winfo_exists():
            staedte_oeffnen()
        if wetter_fenster is not None and wetter_fenster.winfo_exists():
            wetter_oeffnen()
    else:
        status_setzen("Fehler bei der Ausführung. Details siehe Konsole.")


#CSV Display & Close
def tabelle_anzeigen(titel, csv_pfad, fenster_typ):
    global staedte_fenster, wetter_fenster

    if os.path.exists(csv_pfad) == False:
        status_setzen(f"Datei noch nicht vorhanden: {os.path.basename(csv_pfad)}")
        return

    daten_df = pd.read_csv(csv_pfad)

    if fenster_typ == "staedte":
        staedte_schliessen()
    elif fenster_typ == "wetter":
        wetter_schliessen()

    neues_fenster = tk.Toplevel(root)
    neues_fenster.title(titel)
    neues_fenster.geometry("850x420")
    neues_fenster.configure(bg="#1a0b2e")

    rahmen = tk.Frame(neues_fenster, bg="#1a0b2e")
    rahmen.pack(fill="both", expand=True, padx=10, pady=10)

    scroll_y = ttk.Scrollbar(rahmen, orient="vertical")
    scroll_x = ttk.Scrollbar(rahmen, orient="horizontal")

    spalten = list(daten_df.columns)
    tabelle = ttk.Treeview(
        rahmen,
        columns=spalten,
        show="headings",
        yscrollcommand=scroll_y.set,
        xscrollcommand=scroll_x.set
    )

    scroll_y.config(command=tabelle.yview)
    scroll_x.config(command=tabelle.xview)

    for spalte in spalten:
        tabelle.heading(spalte, text=spalte)
        tabelle.column(spalte, width=125, anchor="center")

    for zeile in daten_df.values.tolist():
        tabelle.insert("", "end", values=zeile)

    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    tabelle.pack(fill="both", expand=True)

    if fenster_typ == "staedte":
        staedte_fenster = neues_fenster
        schliessen_cmd = staedte_schliessen
    else:
        wetter_fenster = neues_fenster
        schliessen_cmd = wetter_schliessen

    neues_fenster.protocol("WM_DELETE_WINDOW", schliessen_cmd)

    close_btn = tk.Button(
        neues_fenster,
        text="Schließen",
        width=16,
        bg="#ff2a85",
        fg="#ffffff",
        activebackground="#d91b6c",
        activeforeground="#ffffff",
        relief="flat",
        font=("Segoe UI", 9, "bold"),
        command=schliessen_cmd
    )
    close_btn.pack(pady=(0, 10))


def staedte_oeffnen():
    tabelle_anzeigen("Ergebnisse: staedte.csv", staedte_path, "staedte")


def staedte_schliessen():
    global staedte_fenster
    if staedte_fenster is not None and staedte_fenster.winfo_exists():
        staedte_fenster.destroy()
    staedte_fenster = None


def wetter_oeffnen():
    tabelle_anzeigen("Ergebnisse: wetter.csv", wetter_path, "wetter")


def wetter_schliessen():
    global wetter_fenster
    if wetter_fenster is not None and wetter_fenster.winfo_exists():
        wetter_fenster.destroy()
    wetter_fenster = None


#GUI Setup
root = tk.Tk()
root.title("Fancy Controlpanel")
root.geometry("420x250")
root.resizable(False, False)

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background="#24123d",
    foreground="#ffffff",
    fieldbackground="#24123d",
    rowheight=24
)
style.configure(
    "Treeview.Heading",
    background="#ff2a85",
    foreground="#ffffff",
    font=("Segoe UI", 9, "bold")
)
style.map("Treeview", background=[("selected", "#00b8d4")], foreground=[("selected", "#120621")])

canvas = tk.Canvas(root, width=420, height=250, highlightthickness=0, bg="#1a0b2e")
canvas.pack(fill="both", expand=True)


#Background Image Setup
bg_photo = None
for bild_name in ["gta_bg.jpg", "gta_bg.jpeg", "gta_bg.png"]:
    bild_pfad = os.path.join(target_ordner, bild_name)
    if os.path.exists(bild_pfad):
        try:
            from PIL import Image, ImageTk
            bild = Image.open(bild_pfad).resize((420, 250))
            bg_photo = ImageTk.PhotoImage(bild)
        except Exception:
            if bild_name.lower().endswith(".png"):
                bg_photo = tk.PhotoImage(file=bild_pfad)
        break

if bg_photo is not None:
    canvas.create_image(0, 0, image=bg_photo, anchor="nw")

canvas.create_text(
    211, 29,
    text="Deutschen Stadtnamen eingeben:",
    fill="#120621",
    font=("Segoe UI", 11, "bold")
)
canvas.create_text(
    210, 28,
    text="Deutschen Stadtnamen eingeben:",
    fill="#ffffff",
    font=("Segoe UI", 11, "bold")
)

eingabe_frame = tk.Frame(canvas, bg="#1a0b2e", bd=0)
canvas.create_window(210, 66, window=eingabe_frame)

stadt_entry = tk.Entry(
    eingabe_frame,
    width=24,
    bg="#24123d",
    fg="#ffffff",
    insertbackground="#00f0ff",
    relief="flat",
    highlightthickness=1,
    highlightbackground="#ff2a85",
    highlightcolor="#00f0ff",
    font=("Segoe UI", 10)
)
stadt_entry.pack(side="left", ipady=3, padx=(0, 8))
stadt_entry.bind("<Return>", pipeline_starten)

start_btn = tk.Button(
    eingabe_frame,
    text="Starten",
    width=10,
    bg="#ff2a85",
    fg="#ffffff",
    activebackground="#d91b6c",
    activeforeground="#ffffff",
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    command=pipeline_starten
)
start_btn.pack(side="left", ipady=2)

status_shadow = canvas.create_text(
    211, 106,
    text="Bereit.",
    fill="#120621",
    font=("Segoe UI", 9, "bold")
)
status_text = canvas.create_text(
    210, 105,
    text="Bereit.",
    fill="#6ef7ff",
    font=("Segoe UI", 9, "bold")
)

listen_frame = tk.Frame(canvas, bg="#1a0b2e", bd=0)
canvas.create_window(210, 175, window=listen_frame)

open_btn_style = {
    "width": 16,
    "bg": "#24123d",
    "fg": "#5ce1e6",
    "activebackground": "#381d5e",
    "activeforeground": "#ffffff",
    "relief": "flat",
    "highlightthickness": 1,
    "highlightbackground": "#00f0ff",
    "font": ("Segoe UI", 9, "bold")
}

close_btn_style = {
    "width": 16,
    "bg": "#24123d",
    "fg": "#ff7eb6",
    "activebackground": "#381d5e",
    "activeforeground": "#ffffff",
    "relief": "flat",
    "highlightthickness": 1,
    "highlightbackground": "#ff2a85",
    "font": ("Segoe UI", 9, "bold")
}

staedte_open_btn = tk.Button(listen_frame, text="Städte öffnen", command=staedte_oeffnen, **open_btn_style)
staedte_open_btn.grid(row=0, column=0, padx=6, pady=5, ipady=2)

staedte_close_btn = tk.Button(listen_frame, text="Städte schließen", command=staedte_schliessen, **close_btn_style)
staedte_close_btn.grid(row=0, column=1, padx=6, pady=5, ipady=2)

wetter_open_btn = tk.Button(listen_frame, text="Wetter öffnen", command=wetter_oeffnen, **open_btn_style)
wetter_open_btn.grid(row=1, column=0, padx=6, pady=5, ipady=2)

wetter_close_btn = tk.Button(listen_frame, text="Wetter schließen", command=wetter_schliessen, **close_btn_style)
wetter_close_btn.grid(row=1, column=1, padx=6, pady=5, ipady=2)


#Mainloop
root.mainloop()