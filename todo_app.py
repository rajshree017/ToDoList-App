"""
╔══════════════════════════════════════════════════════╗
║         ADVANCED TO-DO LIST APPLICATION              ║
║   Python | Tkinter | JSON | Priority | Due Date      ║
╚══════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
from datetime import datetime

# ============================================================
#  COLORS
# ============================================================
BG_COLOR   = "#1E1E2E"
CARD_COLOR = "#2A2A3E"
PRIMARY    = "#7C3AED"
SUCCESS    = "#10B981"
DANGER     = "#EF4444"
WARNING    = "#F59E0B"
TEXT_COLOR = "#F8F8F2"
SUBTEXT    = "#A0A0B0"
DONE_COLOR = "#6B7280"

PRIORITY_COLORS = {
    "High"   : "#EF4444",
    "Medium" : "#F59E0B",
    "Low"    : "#10B981"
}

CATEGORIES = ["Work", "Personal", "Study", "Health", "Shopping", "Other"]
DATA_FILE  = "todos_advanced.json"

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
class AdvancedTodoApp:
    def __init__(self, root):
        self.root    = root
        self.todos   = load_todos()
        self.filtered = []

        self.root.title("Advanced To-Do List")
        self.root.geometry("700x750")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.build_ui()
        self.refresh_list()

    # ============================================================
    #  BUILD UI
    # ============================================================
    def build_ui(self):
        # ---- TITLE ----
        title_frame = tk.Frame(self.root, bg=PRIMARY, pady=12)
        title_frame.pack(fill='x')
        tk.Label(title_frame, text="✅ Advanced To-Do List",
                 font=("Segoe UI", 18, "bold"),
                 bg=PRIMARY, fg=TEXT_COLOR).pack()
        tk.Label(title_frame,
                 text=datetime.now().strftime("%A, %d %B %Y"),
                 font=("Segoe UI", 10), bg=PRIMARY, fg="#D8B4FE").pack()

        # ---- SEARCH BAR ----
        search_frame = tk.Frame(self.root, bg=BG_COLOR, pady=10)
        search_frame.pack(fill='x', padx=20)

        tk.Label(search_frame, text="🔍", font=("Segoe UI", 13),
                 bg=BG_COLOR, fg=SUBTEXT).pack(side='left')

        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.refresh_list())
        search_entry = tk.Entry(search_frame, textvariable=self.search_var,
                font=("Segoe UI", 11), bg=CARD_COLOR,
                fg=TEXT_COLOR, insertbackground=TEXT_COLOR,
                relief='flat', bd=6)
        search_entry.pack(side='left', fill='x', expand=True, ipady=6, padx=5)
        search_entry.insert(0, "Search tasks...")
        search_entry.bind('<FocusIn>',  lambda e: search_entry.delete(0, tk.END)
                          if search_entry.get() == "Search tasks..." else None)
        search_entry.bind('<FocusOut>', lambda e: search_entry.insert(0, "Search tasks...")
                          if not search_entry.get() else None)

        # ---- ADD TASK SECTION ----
        add_frame = tk.LabelFrame(self.root, text=" ➕ Add New Task ",
                font=("Segoe UI", 10, "bold"),
                bg=BG_COLOR, fg=PRIMARY,
                bd=1, relief='groove', pady=10, padx=10)
        add_frame.pack(fill='x', padx=20, pady=5)

        # Task name
        tk.Label(add_frame, text="Task:", font=("Segoe UI", 10),
                 bg=BG_COLOR, fg=TEXT_COLOR).grid(row=0, column=0, sticky='w', pady=3)
        self.task_entry = tk.Entry(add_frame, font=("Segoe UI", 11),
                bg=CARD_COLOR, fg=TEXT_COLOR,
                insertbackground=TEXT_COLOR, relief='flat', bd=6)
        self.task_entry.grid(row=0, column=1, columnspan=3,
                             sticky='ew', padx=5, ipady=6)
        self.task_entry.bind('<Return>', lambda e: self.add_task())

        # Priority
        tk.Label(add_frame, text="Priority:", font=("Segoe UI", 10),
                 bg=BG_COLOR, fg=TEXT_COLOR).grid(row=1, column=0, sticky='w', pady=3)
        self.priority_var = tk.StringVar(value="Medium")
        priority_menu = ttk.Combobox(add_frame, textvariable=self.priority_var,
                values=["High", "Medium", "Low"],
                state='readonly', width=10,
                font=("Segoe UI", 10))
        priority_menu.grid(row=1, column=1, sticky='w', padx=5)

        # Category
        tk.Label(add_frame, text="Category:", font=("Segoe UI", 10),
                 bg=BG_COLOR, fg=TEXT_COLOR).grid(row=1, column=2, sticky='w', pady=3)
        self.category_var = tk.StringVar(value="Personal")
        category_menu = ttk.Combobox(add_frame, textvariable=self.category_var,
                values=CATEGORIES, state='readonly',
                width=12, font=("Segoe UI", 10))
        category_menu.grid(row=1, column=3, sticky='w', padx=5)

        # Due date
        tk.Label(add_frame, text="Due Date:", font=("Segoe UI", 10),
                 bg=BG_COLOR, fg=TEXT_COLOR).grid(row=2, column=0, sticky='w', pady=3)
        self.due_entry = tk.Entry(add_frame, font=("Segoe UI", 11),
                bg=CARD_COLOR, fg=TEXT_COLOR,
                insertbackground=TEXT_COLOR, relief='flat',
                bd=6, width=15)
        self.due_entry.grid(row=2, column=1, sticky='w', padx=5, ipady=6)
        self.due_entry.insert(0, "DD-MM-YYYY")
        self.due_entry.bind('<FocusIn>',  lambda e: self.due_entry.delete(0, tk.END)
                            if self.due_entry.get() == "DD-MM-YYYY" else None)
        self.due_entry.bind('<FocusOut>', lambda e: self.due_entry.insert(0, "DD-MM-YYYY")
                            if not self.due_entry.get() else None)

        # Add button
        tk.Button(add_frame, text="  Add Task  ",
                font=("Segoe UI", 11, "bold"),
                bg=PRIMARY, fg=TEXT_COLOR,
                relief='flat', cursor='hand2',
                command=self.add_task).grid(row=2, column=3, padx=5, ipady=6)

        add_frame.columnconfigure(1, weight=1)

        # ---- FILTERS ----
        filter_frame = tk.Frame(self.root, bg=BG_COLOR, pady=5)
        filter_frame.pack(fill='x', padx=20)

        tk.Label(filter_frame, text="Filter:",
                 font=("Segoe UI", 10, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR).pack(side='left')

        self.filter_var = tk.StringVar(value="All")
        for label in ["All", "Active", "Completed"]:
            tk.Radiobutton(filter_frame, text=label,
                    variable=self.filter_var, value=label,
                    font=("Segoe UI", 10), bg=BG_COLOR,
                    fg=TEXT_COLOR, selectcolor=PRIMARY,
                    activebackground=BG_COLOR,
                    command=self.refresh_list).pack(side='left', padx=5)

        tk.Label(filter_frame, text=" | Category:",
                 font=("Segoe UI", 10, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR).pack(side='left')

        self.cat_filter_var = tk.StringVar(value="All")
        cat_filter = ttk.Combobox(filter_frame, textvariable=self.cat_filter_var,
                values=["All"] + CATEGORIES,
                state='readonly', width=10,
                font=("Segoe UI", 10))
        cat_filter.pack(side='left', padx=5)
        cat_filter.bind('<<ComboboxSelected>>', lambda e: self.refresh_list())

        tk.Label(filter_frame, text=" Priority:",
                 font=("Segoe UI", 10, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR).pack(side='left')

        self.pri_filter_var = tk.StringVar(value="All")
        pri_filter = ttk.Combobox(filter_frame, textvariable=self.pri_filter_var,
                values=["All", "High", "Medium", "Low"],
                state='readonly', width=8,
                font=("Segoe UI", 10))
        pri_filter.pack(side='left', padx=5)
        pri_filter.bind('<<ComboboxSelected>>', lambda e: self.refresh_list())

        # ---- STATS ----
        self.stats_label = tk.Label(self.root, text="",
                font=("Segoe UI", 10), bg=BG_COLOR, fg=SUBTEXT)
        self.stats_label.pack(anchor='w', padx=20)

        # ---- TASK LIST ----
        list_frame = tk.Frame(self.root, bg=BG_COLOR)
        list_frame.pack(fill='both', expand=True, padx=20, pady=5)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')

        self.listbox = tk.Listbox(list_frame,
                font=("Segoe UI", 11), bg=CARD_COLOR,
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

        tk.Button(btn_frame, text="📋 Details",
                font=("Segoe UI", 10, "bold"),
                bg=WARNING, fg=TEXT_COLOR,
                relief='flat', cursor='hand2',
                command=self.show_details).pack(side='left', padx=5, ipady=6, ipadx=10)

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

        due = self.due_entry.get().strip()
        if due == "DD-MM-YYYY": due = ""

        # Validate date
        if due:
            try:
                datetime.strptime(due, "%d-%m-%Y")
            except ValueError:
                messagebox.showerror("Error", "Invalid date! Use DD-MM-YYYY format.")
                return

        self.todos.append({
            'task'      : task,
            'done'      : False,
            'priority'  : self.priority_var.get(),
            'category'  : self.category_var.get(),
            'due_date'  : due,
            'added_at'  : datetime.now().strftime('%d-%m-%Y %H:%M')
        })
        save_todos(self.todos)
        self.task_entry.delete(0, tk.END)
        self.due_entry.delete(0, tk.END)
        self.due_entry.insert(0, "DD-MM-YYYY")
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
        if messagebox.askyesno("Confirm", f"Delete '{self.todos[idx]['task']}'?"):
            self.todos.pop(idx)
            save_todos(self.todos)
            self.refresh_list()

    def show_details(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task!")
            return
        idx  = self.get_actual_index(selected[0])
        todo = self.todos[idx]

        detail_win = tk.Toplevel(self.root)
        detail_win.title("Task Details")
        detail_win.geometry("350x250")
        detail_win.configure(bg=BG_COLOR)
        detail_win.resizable(False, False)

        tk.Label(detail_win, text="📋 Task Details",
                 font=("Segoe UI", 14, "bold"),
                 bg=BG_COLOR, fg=TEXT_COLOR).pack(pady=10)

        details = [
            ("Task",     todo['task']),
            ("Priority", todo['priority']),
            ("Category", todo['category']),
            ("Due Date", todo['due_date'] or "Not set"),
            ("Status",   "✔ Done" if todo['done'] else "○ Pending"),
            ("Added",    todo['added_at']),
        ]

        for label, value in details:
            row = tk.Frame(detail_win, bg=CARD_COLOR, pady=4, padx=10)
            row.pack(fill='x', padx=15, pady=2)
            tk.Label(row, text=f"{label}:", font=("Segoe UI", 10, "bold"),
                     bg=CARD_COLOR, fg=SUBTEXT, width=10, anchor='w').pack(side='left')
            tk.Label(row, text=value, font=("Segoe UI", 10),
                     bg=CARD_COLOR, fg=TEXT_COLOR).pack(side='left')

    def clear_all(self):
        if not self.todos: return
        if messagebox.askyesno("Confirm", "Clear all tasks?"):
            self.todos = []
            save_todos(self.todos)
            self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        self.filtered = []

        search     = self.search_var.get().lower()
        filter_val = self.filter_var.get()
        cat_filter = self.cat_filter_var.get()
        pri_filter = self.pri_filter_var.get()

        if search == "search tasks...": search = ""

        today = datetime.now().date()

        for todo in self.todos:
            if filter_val == "Active"    and todo['done']:     continue
            if filter_val == "Completed" and not todo['done']: continue
            if cat_filter != "All" and todo.get('category') != cat_filter: continue
            if pri_filter != "All" and todo.get('priority') != pri_filter: continue
            if search and search not in todo['task'].lower(): continue
            self.filtered.append(todo)

        for todo in self.filtered:
            status   = "✔" if todo['done'] else "○"
            priority = todo.get('priority', 'Medium')
            category = todo.get('category', 'Personal')
            due      = todo.get('due_date', '')

            # Check overdue
            overdue = ""
            if due and not todo['done']:
                try:
                    due_date = datetime.strptime(due, "%d-%m-%Y").date()
                    if due_date < today:
                        overdue = " ⚠️ OVERDUE"
                    elif due_date == today:
                        overdue = " 🔔 TODAY"
                except: pass

            due_str = f" | 📅 {due}" if due else ""
            display = f"  {status}  [{priority}] [{category}]  {todo['task']}{due_str}{overdue}"
            self.listbox.insert(tk.END, display)

            # Color coding
            if todo['done']:
                self.listbox.itemconfig(tk.END, fg=DONE_COLOR)
            elif overdue:
                self.listbox.itemconfig(tk.END, fg=DANGER)
            else:
                self.listbox.itemconfig(tk.END, fg=PRIORITY_COLORS.get(priority, TEXT_COLOR))

        # Stats
        total     = len(self.todos)
        completed = sum(1 for t in self.todos if t['done'])
        active    = total - completed
        overdue_count = 0
        for t in self.todos:
            if not t['done'] and t.get('due_date'):
                try:
                    if datetime.strptime(t['due_date'], "%d-%m-%Y").date() < today:
                        overdue_count += 1
                except: pass

        self.stats_label.config(
            text=f"Total: {total}  |  Active: {active}  |  Done: {completed}  |  Overdue: {overdue_count}")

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
    app  = AdvancedTodoApp(root)
    root.mainloop()