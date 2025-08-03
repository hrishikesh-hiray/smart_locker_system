import random
import datetime
from utils.file_handler import read_data, write_data
from core.locker_manager import assign_locker, release_locker

def generate_pin():
    return str(random.randint(100000, 999999))

def store_package(recipient, size):
    pin = generate_pin()
    locker_id = assign_locker(size)
    timestamp = datetime.datetime.now().isoformat()
    package = {
        "recipient": recipient,
        "locker_id": locker_id,
        "pin": pin,
        "timestamp": timestamp
    }

    data = read_data("packages")
    data["active_packages"].append(package)
    write_data("packages", data)
    return locker_id, pin

def retrieve_package(locker_id, pin):
    data = read_data("packages")
    for pkg in data["active_packages"]:
        if pkg["locker_id"] == int(locker_id) and pkg["pin"] == pin:
            data["active_packages"].remove(pkg)
            data["expired_packages"].append(pkg)
            write_data("packages", data)
            release_locker(int(locker_id))
            return True
    return False
