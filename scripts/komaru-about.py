#!/usr/bin/env python3
import tkinter as tk
import platform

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
                    raw = line.split(':')[1].strip()
                    clean = raw.replace('(R)', '').replace('(TM)', '').replace('CPU', '')
                    return ' '.join(clean.split())
    except Exception:
        return platform.processor() or "x86_64 CPU"

root = tk.Tk()
root.title("О системе — KomaruOS")
root.geometry("440x360")
root.resizable(False, False)
root.configure(bg="#141418")

frame = tk.Frame(root, bg="#141418", padx=25, pady=20)
frame.pack(expand=True, fill="both")

canvas = tk.Canvas(frame, width=64, height=64, bg="#141418", highlightthickness=0)
canvas.pack(pady=(0, 8))
canvas.create_oval(6, 6, 58, 58, fill="#2b2d3a", outline="#6366f1", width=2)
canvas.create_text(32, 32, text="K", font=("Sans", 26, "bold"), fill="#ffffff")

title = tk.Label(frame, text="KomaruOS 1.0", font=("Sans", 20, "bold"), bg="#141418", fg="#ffffff")
title.pack()

subtitle = tk.Label(frame, text="Hybrid Mobile & Desktop Environment", font=("Sans", 10), bg="#141418", fg="#8e8e93")
subtitle.pack(pady=(0, 18))

info_box = tk.Frame(frame, bg="#1f1f26", padx=15, pady=12)
info_box.pack(fill="x")

specs = [
    ("Версия ОС:", "KomaruOS 1.1 (Pre-Alpha)"),
    ("Ядро:", f"Linux {platform.release().split('-')[0]}"),
    ("Процессор:", get_cpu()[:34]),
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
