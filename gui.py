import tkinter as tk
from tkinter import ttk, messagebox
from recommendation import RecommendationEngine

engine = RecommendationEngine("dataset_books.csv")


def recommend():
    name = name_entry.get().strip()
    interest = interest_entry.get().strip()

    if name == "":
        messagebox.showerror("Error", "Please enter your name")
        return

    if interest == "":
        messagebox.showerror("Error", "Please enter your interest")
        return

    books = engine.recommend(interest)

    output.delete("1.0", tk.END)

    output.insert(tk.END, f"Hello, {name}!\n")
    output.insert(tk.END, "=" * 55 + "\n\n")

    if len(books) == 0:
        output.insert(tk.END, "No matching books found.")
        progress["value"] = 0
        return

    progress["value"] = books.iloc[0]["Score"] * 25

    for _, row in books.iterrows():
        output.insert(tk.END, f"📚 Book : {row['Title']}\n")
        output.insert(tk.END, f"📂 Category : {row['Category']}\n")
        output.insert(tk.END, f"⭐ Score : {row['Score']}\n")
        output.insert(tk.END, "-" * 50 + "\n")


def clear():
    name_entry.delete(0, tk.END)
    interest_entry.delete(0, tk.END)
    output.delete("1.0", tk.END)
    progress["value"] = 0


root = tk.Tk()
root.title("Smart Book Recommendation System")
root.geometry("800x650")
root.configure(bg="#fff8dc")

title = tk.Label(
    root,
    text="📚 Smart Book Recommendation System",
    font=("Arial", 22, "bold"),
    bg="#fff8dc",
    fg="darkblue"
)
title.pack(pady=15)

tk.Label(
    root,
    text="Student Name",
    bg="#fff8dc",
    font=("Arial", 11)
).pack()

name_entry = ttk.Entry(root, width=60)
name_entry.pack(pady=5)

tk.Label(
    root,
    text="Book Interests",
    bg="#fff8dc",
    font=("Arial", 11)
).pack()

interest_entry = ttk.Entry(root, width=60)
interest_entry.pack(pady=5)

frame = tk.Frame(root, bg="#fff8dc")
frame.pack(pady=10)

ttk.Button(frame, text="Recommend Books", command=recommend).grid(row=0, column=0, padx=5)
ttk.Button(frame, text="Clear", command=clear).grid(row=0, column=1, padx=5)

progress = ttk.Progressbar(root, length=450, mode="determinate")
progress.pack(pady=10)

output = tk.Text(root, width=90, height=20, font=("Consolas", 11))
output.pack(pady=10)

footer = tk.Label(
    root,
    text="Book Recommendation System | Python Project",
    bg="#fff8dc",
    fg="gray"
)
footer.pack(side="bottom", pady=5)

root.mainloop()