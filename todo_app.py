"""
╔══════════════════════════════════════════════════════╗
║           TO-DO LIST APPLICATION                     ║
║         Python | Tkinter | File I/O                  ║
╚══════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import messagebox, font
import json
import os
from datetime import datetime

# ============================================================
#  COLORS
# ============================================================
BG_COLOR      = "#1E1E2E"
CARD_COLOR    = "#2A2A3E"
PRIMARY       = "#7C3AED"
PRIMARY_HOVER = "#6D28D9"
SUCCESS       = "#10B981"
DANGER        = "#EF4444"
TEXT_COLOR    = "#F8F8F2"
SUBTEXT       = "#A0A0B0"
DONE_COLOR    = "#6B7280"

DATA_FILE = "todos.json"

# ============================================================
#  LOAD / SAVE
# ============================================================
def load_todos():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(DATA_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

# ============================================================
#  MAIN APP
# ============================================================
class TodoApp:
    def __init__(self, root):
        self.root  = root
        self.todos = load_todos()

        self.root.title("To-Do List App")
        self.root.geometry("500x650")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.build_ui()
        self.refresh_list()

    def build_ui(self):
        # ---- TITLE ----
        title_frame = tk.Frame(self.root, bg=PRIMARY, pady=15)
        title_frame.pack(fill='x')
        tk.Label(title_frame, text="✅ To-Do List",
                 font=("Segoe UI", 20, "bold"),
                 bg=PRIMARY, fg=TEXT_COLOR).pack()
        self.date_label = tk.Label(title_frame,
                 text=datetime.now().strftime("%A, %d %B %Y"),
                 font=("Segoe UI", 10), bg=PRIMARY, fg="#D8B4FE")
        self.date_label.pack()

        # ---- INPUT AREA ----
        input_frame = tk.Frame(self.root, bg=BG_COLOR, pady=15)
        input_frame.pack(fill='x', padx=20)

        tk.Label(input_frame, text="Add New Task",
                 font=("Segoe UI", 11, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor='w')

        entry_frame = tk.Frame(input_frame, bg=BG_COLOR)
        entry_frame.pack(fill='x', pady=5)

        self.task_entry = tk.Entry(entry_frame,
                font=("Segoe UI", 12), bg=CARD_COLOR,
                fg=TEXT_COLOR, insertbackground=TEXT_COLOR,
                relief='flat', bd=8)
        self.task_entry.pack(side='left', fill='x', expand=True, ipady=8)
        self.task_entry.bind('<Return>', lambda e: self.add_task())

        add_btn = tk.Button(entry_frame, text="  Add  ",
                font=("Segoe UI", 11, "bold"),
                bg=PRIMARY, fg=TEXT_COLOR,
                relief='flat', bd=0, cursor='hand2',
                command=self.add_task)
        add_btn.pack(side='left', padx=(8, 0), ipady=8, ipadx=5)

        # ---- STATS ----
        self.stats_label = tk.Label(self.root, text="",
                font=("Segoe UI", 10), bg=BG_COLOR, fg=SUBTEXT)
        self.stats_label.pack(anchor='w', padx=20)

        # ---- FILTER BUTTONS ----
        filter_frame = tk.Frame(self.root, bg=BG_COLOR, pady=5)
        filter_frame.pack(fill='x', padx=20)

        self.filter_var = tk.StringVar(value="All")
        for label in ["All", "Active", "Completed"]:
            rb = tk.Radiobutton(filter_frame, text=label,
                    variable=self.filter_var, value=label,
                    font=("Segoe UI", 10), bg=BG_COLOR,
                    fg=TEXT_COLOR, selectcolor=PRIMARY,
                    activebackground=BG_COLOR,
                    command=self.refresh_list)
            rb.pack(side='left', padx=5)

        # ---- TASK LIST ----
        list_frame = tk.Frame(self.root, bg=BG_COLOR)
        list_frame.pack(fill='both', expand=True, padx=20, pady=5)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')

        self.listbox = tk.Listbox(list_frame,
                font=("Segoe UI", 12), bg=CARD_COLOR,
                fg=TEXT_COLOR, selectbackground=PRIMARY,
                relief='flat', bd=0,
                yscrollcommand=scrollbar.set,
                activestyle='none', cursor='hand2')
        self.listbox.pack(fill='both', expand=True)
        scrollbar.config(command=self.listbox.yview)

        # ---- ACTION BUTTONS ----
        btn_frame = tk.Frame(self.root, bg=BG_COLOR, pady=10)
        btn_frame.pack(fill='x', padx=20)

        tk.Button(btn_frame, text="✔ Complete",
                font=("Segoe UI", 10, "bold"),
                bg=SUCCESS, fg=TEXT_COLOR,
                relief='flat', cursor='hand2',
                command=self.toggle_done).pack(side='left', padx=5, ipady=6, ipadx=10)

        tk.Button(btn_frame, text="🗑 Delete",
                font=("Segoe UI", 10, "bold"),
                bg=DANGER, fg=TEXT_COLOR,
                relief='flat', cursor='hand2',
                command=self.delete_task).pack(side='left', padx=5, ipady=6, ipadx=10)

        tk.Button(btn_frame, text="🗑 Clear All",
                font=("Segoe UI", 10, "bold"),
                bg=CARD_COLOR, fg=SUBTEXT,
                relief='flat', cursor='hand2',
                command=self.clear_all).pack(side='right', padx=5, ipady=6, ipadx=10)

    # ============================================================
    #  ACTIONS
    # ============================================================
    def add_task(self):
        task = self.task_entry.get().strip()
        if not task:
            messagebox.showwarning("Warning", "Please enter a task!")
            return
        self.todos.append({
            'task'     : task,
            'done'     : False,
            'added_at' : datetime.now().strftime('%d-%m-%Y %H:%M')
        })
        save_todos(self.todos)
        self.task_entry.delete(0, tk.END)
        self.refresh_list()

    def toggle_done(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task!")
            return
        idx = self.get_actual_index(selected[0])
        self.todos[idx]['done'] = not self.todos[idx]['done']
        save_todos(self.todos)
        self.refresh_list()

    def delete_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task!")
            return
        idx = self.get_actual_index(selected[0])
        task = self.todos[idx]['task']
        if messagebox.askyesno("Confirm", f"Delete '{task}'?"):
            self.todos.pop(idx)
            save_todos(self.todos)
            self.refresh_list()

    def clear_all(self):
        if not self.todos:
            return
        if messagebox.askyesno("Confirm", "Clear all tasks?"):
            self.todos = []
            save_todos(self.todos)
            self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        self.filtered = []

        filter_val = self.filter_var.get()
        for todo in self.todos:
            if filter_val == "Active"    and todo['done']:     continue
            if filter_val == "Completed" and not todo['done']: continue
            self.filtered.append(todo)

        for todo in self.filtered:
            prefix = "✔  " if todo['done'] else "○  "
            self.listbox.insert(tk.END, f"  {prefix}{todo['task']}")
            if todo['done']:
                self.listbox.itemconfig(tk.END, fg=DONE_COLOR)

        # Update stats
        total     = len(self.todos)
        completed = sum(1 for t in self.todos if t['done'])
        active    = total - completed
        self.stats_label.config(
            text=f"Total: {total}  |  Active: {active}  |  Completed: {completed}")

    def get_actual_index(self, filtered_idx):
        selected_task = self.filtered[filtered_idx]['task']
        for i, todo in enumerate(self.todos):
            if todo['task'] == selected_task:
                return i
        return filtered_idx

# ============================================================
#  MAIN
# ============================================================
if __name__ == "__main__":
    root = tk.Tk()
    app  = TodoApp(root)
    root.mainloop()