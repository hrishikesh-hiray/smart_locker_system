import sys
import os

# Add the project root to PYTHONPATH
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Now safe to import local modules
from core.expiry_checker import check_expired_packages
import threading

# Start background task
threading.Thread(target=check_expired_packages, daemon=True).start()

# Start GUI
from gui.app import LockerApp

app = LockerApp()
app.mainloop()