from utils.file_handler import read_data, write_data

def get_available_lockers():
    data = read_data("lockers")
    return data["lockers"]

def assign_locker(size):
    lockers = get_available_lockers()
    for locker in lockers:
        if locker["size"] == size and locker["status"] == "available":
            locker["status"] = "occupied"
            break
    write_data("lockers", {"lockers": lockers})
    return locker["id"]

def release_locker(locker_id):
    lockers = get_available_lockers()
    for locker in lockers:
        if locker["id"] == locker_id:
            locker["status"] = "available"
            break
    write_data("lockers", {"lockers": lockers})
