import time
import datetime
from utils.file_handler import read_data, write_data
from core.locker_manager import release_locker

def check_expired_packages():
    while True:
        now = datetime.datetime.now()
        data = read_data("packages")
        expired = []

        for pkg in data["active_packages"]:
            pkg_time = datetime.datetime.fromisoformat(pkg["timestamp"])
            if (now - pkg_time).total_seconds() > 86400:  # 24 hrs
                expired.append(pkg)
                release_locker(pkg["locker_id"])

        for exp in expired:
            data["active_packages"].remove(exp)
            data["expired_packages"].append(exp)

        write_data("packages", data)
        time.sleep(3600)  # Check every hour
