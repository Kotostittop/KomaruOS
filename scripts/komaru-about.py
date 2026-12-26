#!/usr/bin/env python3
import tkinter as tk
import platform
import os

def get_ram():
    try:
        with open('/proc/meminfo') as f:
            for line in f:
                if line.startswith('MemTotal:'):
                    kb = int(line.split()[1])
                    return f"{round(kb / 1024 / 1024, 1)} ГБ ОЗУ"
    except Exception:
        return "Неизвестно"

def get_cpu():
    try:
        with open('/proc/cpuinfo') as f:
            for line in f:
                if line.startswith('model name'):
                    return line.split(':')[1].strip()
    except Exception:
        return platform.processor() or "x86_64 CPU"

root = tk.Tk()
root.title("О системе — KomaruOS")
root.geometry("420x340")
root.resizable(False, False)
root.configure(bg="#141418")

frame = tk.Frame(root, bg="#141418", padx=25, pady=20)
frame.pack(expand=True, fill="both")

logo = tk.Label(frame, text="🐾", font=("Sans", 38), bg="#141418", fg="#ffffff")
logo.pack(pady=(0, 5))

title = tk.Label(frame, text="KomaruOS 1.0", font=("Sans", 20, "bold"), bg="#141418", fg="#ffffff")
title.pack()

subtitle = tk.Label(frame, text="Hybrid Mobile & Desktop Environment", font=("Sans", 10), bg="#141418", fg="#8e8e93")
subtitle.pack(pady=(0, 18))

info_box = tk.Frame(frame, bg="#1f1f26", padx=15, pady=12)
info_box.pack(fill="x")

specs = [
    ("Версия ОС:", "KomaruOS 1.0 (Pre-Alpha)"),
    ("Ядро:", f"Linux {platform.release().split('-')[0]}"),
    ("Процессор:", get_cpu()[:32]),
    ("Память:", get_ram()),
    ("Слои запуска:", ".ipa (iOS) • .apk (Android) • .exe (Win)")
]

for label_text, val_text in specs:
    row = tk.Frame(info_box, bg="#1f1f26")
    row.pack(fill="x", pady=3)
    tk.Label(row, text=label_text, font=("Sans", 9, "bold"), bg="#1f1f26", fg="#a1a1aa").pack(side="left")
    tk.Label(row, text=val_text, font=("Sans", 9), bg="#1f1f26", fg="#ffffff").pack(side="right")

btn = tk.Button(frame, text="Закрыть", command=root.destroy, bg="#2c2c35", fg="#ffffff",
                activebackground="#3a3a45", activeforeground="#ffffff", relief="flat", padx=20, pady=5)
btn.pack(pady=(18, 0))

root.mainloop()
