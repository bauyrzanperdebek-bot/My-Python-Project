
import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

CATEGORIES = {
    "Суреттер": [".png", ".jpg", ".jpeg", ".gif", ".webp"],
    "Құжаттар": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Бейнелер": [".mp4", ".avi", ".mkv", ".mov"],
    "Музыка": [".mp3", ".wav", ".ogg"],
    "Архивтер": [".zip", ".rar", ".7z"]
}

def organize_files():
    folder = filedialog.askdirectory(title="Қалтаны таңдаңыз")
    if not folder:
        return

    moved = 0

    for filename in os.listdir(folder):
        source = os.path.join(folder, filename)

        if not os.path.isfile(source):
            continue

        extension = os.path.splitext(filename)[1].lower()
        category = "Басқа файлдар"

        for name, extensions in CATEGORIES.items():
            if extension in extensions:
                category = name
                break

        destination_folder = os.path.join(folder, category)
        os.makedirs(destination_folder, exist_ok=True)

        destination = os.path.join(destination_folder, filename)

        if os.path.exists(destination):
            continue

        shutil.move(source, destination)
        moved += 1

    messagebox.showinfo(
        "Дайын!",
        f"Сұрыпталған файлдар саны: {moved}"
    )

root = tk.Tk()
root.title("File Organizer")
root.geometry("520x360")
root.configure(bg="#111827")
root.resizable(False, False)

title = tk.Label(
    root,
    text="FILE ORGANIZER",
    font=("Arial", 25, "bold"),
    fg="#38bdf8",
    bg="#111827"
)
title.pack(pady=(35, 10))

subtitle = tk.Label(
    root,
    text="Файлдарыңызды автоматты түрде сұрыптаңыз",
    font=("Arial", 11),
    fg="white",
    bg="#111827"
)
subtitle.pack(pady=10)

categories = tk.Label(
    root,
    text="Суреттер  •  Құжаттар  •  Бейнелер\n"
         "Музыка  •  Архивтер  •  Басқа файлдар",
    font=("Arial", 11),
    fg="#cbd5e1",
    bg="#111827",
    justify="center"
)
categories.pack(pady=20)

button = tk.Button(
    root,
    text="ҚАЛТАНЫ ТАҢДАУ ЖӘНЕ СҰРЫПТАУ",
    command=organize_files,
    font=("Arial", 11, "bold"),
    bg="#0284c7",
    fg="white",
    activebackground="#0369a1",
    activeforeground="white",
    relief="flat",
    padx=18,
    pady=14,
    cursor="hand2"
)
button.pack(pady=20)

footer = tk.Label(
    root,
    text="Python Project • File Management",
    font=("Arial", 9),
    fg="#64748b",
    bg="#111827"
)
footer.pack(side="bottom", pady=15)

root.mainloop()
