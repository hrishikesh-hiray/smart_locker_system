import datetime

def format_time(iso_str):
    dt = datetime.datetime.fromisoformat(iso_str)
    return dt.strftime("%Y-%m-%d %H:%M")