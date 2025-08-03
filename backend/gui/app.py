import tkinter as tk
from gui.screens.home_screen import HomeScreen

class LockerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart Parcel Locker System")
        self.geometry("500x400")
        self.resizable(False, False)
        self.show_home()

    def show_home(self):
        self.clear_screen()
        HomeScreen(self).pack()

    def clear_screen(self):
        for widget in self.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    app = LockerApp()
    app.mainloop()
