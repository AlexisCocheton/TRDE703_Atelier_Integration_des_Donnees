import tkinter as tk
from tkinter import filedialog
import csv
from tkinter import ttk
import pandas as pd

root = tk.Tk()
root.withdraw()  # Masquer la fenêtre principale

file_path = filedialog.askopenfilename(
    title="Sélectionnez un fichier CSV",
    filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
)

if file_path:
    chunks = pd.read_csv(file_path, sep='\t', encoding='utf-8', chunksize=100, on_bad_lines='skip')
    df = next(chunks)
    
    # Créer une nouvelle fenêtre
    window = tk.Tk()
    window.title("10 premières lignes")
    window.geometry("1400x700")
    
    # Créer un Treeview pour afficher le dataframe
    frame = ttk.Frame(window)
    frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    tree = ttk.Treeview(frame)
    tree.pack(fill=tk.BOTH, expand=True)
    
    # Ajouter une scrollbar
    scrollbar = ttk.Scrollbar(frame, orient=tk.HORIZONTAL, command=tree.xview)
    scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
    tree.config(xscroll=scrollbar.set)
    
    # Configurer les colonnes du Treeview
    df_50 = df.head(10)
    columns = list(df_50.columns)
    tree['columns'] = columns
    tree.column('#0', width=0, stretch=tk.NO)
    
    for col in columns:
        tree.column(col, anchor=tk.W, width=100)
        tree.heading(col, text=col)
    
    # Ajouter les données
    for idx, row in df_50.iterrows():
        values = [row[col] for col in columns]
        tree.insert('', tk.END, values=values)

    window.mainloop()

root.destroy()