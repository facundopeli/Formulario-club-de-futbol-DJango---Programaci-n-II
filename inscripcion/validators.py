from datetime import date

def edad(fecha):
    today = date.today()
    return today.year - fecha.year - ((today.month, today.day) < (fecha.month, fecha.day))