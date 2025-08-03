import tkinter as tk
from tkinter import ttk
from core.package_handler import retrieve_package

class PickupScreen(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        ttk.Label(self, text="Retrieve Your Package", font=("Arial", 14)).pack(pady=10)

        self.locker_id = ttk.Entry(self, width=30)
        self.pin = ttk.Entry(self, width=30)

        ttk.Label(self, text="Locker ID").pack()
        self.locker_id.pack(pady=5)

        ttk.Label(self, text="PIN").pack()
        self.pin.pack(pady=5)

        ttk.Button(self, text="Submit", command=self.submit).pack(pady=10)
        self.result = ttk.Label(self, text="", foreground="green")
        self.result.pack()

    def submit(self):
        lid = self.locker_id.get()
        pin = self.pin.get()
        if not lid.isdigit() or not pin:
            self.result.config(text="Invalid input", foreground="red")
            return

        success = retrieve_package(lid, pin)
        if success:
            self.result.config(text="✅ Package Retrieved!", foreground="green")
        else:
            self.result.config(text="❌ Invalid Locker ID or PIN", foreground="red")