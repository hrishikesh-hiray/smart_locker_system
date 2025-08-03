import tkinter as tk
from tkinter import ttk
from gui.screens.dropoff_screen import DropoffScreen
from gui.screens.pickup_screen import PickupScreen
from gui.screens.admin_screen import AdminLoginScreen

class HomeScreen(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        ttk.Label(self, text="Smart Parcel Locker System", font=("Arial", 16)).pack(pady=20)

        ttk.Button(self, text="Drop Off Package", command=self.show_dropoff).pack(pady=10)
        ttk.Button(self, text="Pick Up Package", command=self.show_pickup).pack(pady=10)
        ttk.Button(self, text="Admin Login", command=self.show_admin).pack(pady=10)

    def show_dropoff(self):
        self.master.clear_screen()
        DropoffScreen(self.master).pack()

    def show_pickup(self):
        self.master.clear_screen()
        PickupScreen(self.master).pack()

    def show_admin(self):
        self.master.clear_screen()
        AdminLoginScreen(self.master).pack()
