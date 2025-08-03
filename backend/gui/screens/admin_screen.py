import tkinter as tk
from tkinter import ttk
from utils.file_handler import read_data

class AdminLoginScreen(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        ttk.Label(self, text="Admin Login", font=("Arial", 14)).pack(pady=10)

        self.username = ttk.Entry(self, width=30)
        self.password = ttk.Entry(self, width=30, show="*")

        ttk.Label(self, text="Username").pack()
        self.username.pack(pady=5)

        ttk.Label(self, text="Password").pack()
        self.password.pack(pady=5)

        ttk.Button(self, text="Login", command=self.login).pack(pady=10)
        self.result = ttk.Label(self, text="", foreground="red")
        self.result.pack()

    def login(self):
        from utils.file_handler import read_data
        admins = read_data("admins")
        user = self.username.get()
        pwd = self.password.get()
        if user == admins["admin"]["username"] and pwd == admins["admin"]["password"]:
            self.master.clear_screen()
            AdminDashboardScreen(self.master).pack()
        else:
            self.result.config(text="Invalid credentials", foreground="red")

class AdminDashboardScreen(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        ttk.Label(self, text="Admin Dashboard", font=("Arial", 14)).pack(pady=10)

        data = read_data("packages")
        active = len(data["active_packages"])
        expired = len(data["expired_packages"])
        lockers = read_data("lockers")
        available = sum(1 for l in lockers["lockers"] if l["status"] == "available")
        occupied = sum(1 for l in lockers["lockers"] if l["status"] == "occupied")

        ttk.Label(self, text=f"Total Lockers: {len(lockers['lockers'])}").pack()
        ttk.Label(self, text=f"Available: {available} | Occupied: {occupied}").pack()
        ttk.Label(self, text=f"Active Packages: {active} | Expired: {expired}").pack(pady=10)

        ttk.Button(self, text="Back", command=self.back).pack(pady=10)

    def back(self):
        from gui.screens.home_screen import HomeScreen
        self.master.clear_screen()
        HomeScreen(self.master).pack()