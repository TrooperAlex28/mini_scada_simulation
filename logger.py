import time

def log_event(message, etat, temperature, vibration, compteur):

    import os
    file_path = "prod_log.csv"
    write_header = not os.path.exists(file_path) or os.path.getsize(file_path) == 0
    with open(file_path, "a", encoding="utf-8") as f:
        if write_header:
            f.write("Date,Etat,Temperature,Vibration,Compteur,Message\n")
        row = f"{time.ctime()},{etat},{temperature:.2f},{vibration:.2f},{compteur},{message}\n"
        f.write(row)