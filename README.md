
# Smart Locker System

A robust Python-based Smart Locker System with a graphical user interface (GUI) for secure package drop-off and pickup management. Designed for modularity, extensibility, and reliability, this project streamlines the process of managing lockers, packages, and administrative tasks.

---

## Features

- **Locker Management:** Add, remove, and monitor lockers in real time.
- **Package Handling:** Secure drop-off and pickup with status tracking.
- **Admin Panel:** Admin login, locker, and package management.
- **Expiry Checker:** Automated background process to check and update expired packages.
- **User-Friendly GUI:** Built with Tkinter for intuitive interaction.
- **Persistent Storage:** All data is stored in JSON files for easy backup and migration.
- **Threaded Background Tasks:** Non-blocking expiry checks using Python threading.

---

## Architecture Overview

- **Language:** Python 3.11+
- **GUI Framework:** Tkinter
- **Data Storage:** JSON files (`admins.json`, `lockers.json`, `packages.json`)
- **Directory Structure:**

  ```
  backend/
    main.py                # Entry point
    core/
      expiry_checker.py    # Expiry logic (runs in background thread)
      locker_manager.py    # Locker management
      package_handler.py   # Package management
    data/
      admins.json          # Admin user data
      lockers.json         # Locker data
      packages.json        # Package data
    gui/
      app.py               # Main GUI application
      components/
        custom_widgets.py  # Custom Tkinter widgets
      screens/
        admin_screen.py    # Admin login/management
        dropoff_screen.py  # Drop-off interface
        home_screen.py     # Home screen
        pickup_screen.py   # Pickup interface
    utils/
      file_handler.py      # File I/O utilities
      helpers.py           # Helper functions
  ```

---

## Data Model

- **packages.json**
  ```json
  {
    "active_packages": [
      {
        "id": "PKG001",
        "locker_id": "LCK01",
        "recipient": "John Doe",
        "dropoff_time": "2025-08-03T10:00:00",
        "expiry_time": "2025-08-05T10:00:00"
      }
    ],
    "expired_packages": []
  }
  ```
- **lockers.json**
  ```json
  {
    "LCK01": {"status": "available"},
    "LCK02": {"status": "occupied"}
  }
  ```
- **admins.json**
  ```json
  {
    "admin": {
      "password": "hashed_password"
    }
  }
  ```

---

## Technical Details

- **Threading:**
  - The expiry checker runs in a daemon thread, ensuring the GUI remains responsive.
  - Thread-safe file operations are recommended for production.

- **File Handling:**
  - All file paths are resolved relative to the script location for portability.
  - Data is read/written as JSON; ensure files exist and are valid JSON.

- **GUI:**
  - Built with Tkinter for cross-platform compatibility.
  - Modular screens for home, admin, drop-off, and pickup.
  - Custom widgets for enhanced user experience.

- **Error Handling:**
  - Handles missing files and invalid data gracefully.
  - Displays user-friendly error messages in the GUI.

- **Extensibility:**
  - Easily add new screens or features by extending the `gui/screens` or `core` modules.
  - Data model can be expanded for more complex workflows.

---

## Setup & Usage

### Prerequisites
- Python 3.11 or higher
- Tkinter (usually included with Python)

### Installation
1. Clone the repository:
   ```sh
   git clone <repo-url>
   cd smart_locker_system/backend
   ```
2. (Optional) Create and activate a virtual environment:
   ```sh
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

### Running the Application

From the project root:
```sh
python backend/main.py
```
Or from the backend directory:
```sh
python main.py
```

The GUI will launch, and the background expiry checker will run automatically.

---

## Usage

- Use the GUI to drop off or pick up packages.
- Admins can log in to manage lockers and view package status.
- Locker and package data is updated in real time.

---

## Troubleshooting

- **FileNotFoundError:** Ensure all data files exist in `backend/data/` and are valid JSON.
- **TypeError (list indices must be integers):** Ensure your JSON files match the expected dictionary structure.
- **Tkinter errors:** Make sure Tkinter is installed and your Python version is compatible.

---

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request.

---

## Team

Made by **Team Cyfertrace**.
