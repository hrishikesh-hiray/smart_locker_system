import tkinter as tk
from tkinter import ttk
from core.package_handler import store_package

class DropoffScreen(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        ttk.Label(self, text="Drop Off Package", font=("Arial", 14)).pack(pady=10)

        self.recipient = ttk.Entry(self, width=30)
        self.size_var = tk.StringVar()
        sizes = ["small", "medium", "large"]

        ttk.Label(self, text="Recipient Name").pack()
        self.recipient.pack(pady=5)

        ttk.Label(self, text="Locker Size").pack()
        self.size_menu = ttk.Combobox(self, textvariable=self.size_var, values=sizes)
        self.size_menu.pack(pady=5)

        ttk.Button(self, text="Submit", command=self.submit).pack(pady=10)
        self.result = ttk.Label(self, text="", foreground="green")
        self.result.pack()

    def submit(self):
        recipient = self.recipient.get()
        size = self.size_var.get()
        if not recipient or not size:
            self.result.config(text="Please fill all fields.", foreground="red")
            return

        locker_id, pin = store_package(recipient, size)
        self.result.config(text=f"Locker #{locker_id} | PIN: {pin}", foreground="blue")
