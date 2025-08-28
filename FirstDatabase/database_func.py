import sqlite3
import numpy as np

def check_query(query, cursor):
    cursor.execute("SELECT EXISTS(SELECT 1 FROM Gamers WHERE country = ?)", (query, ))
    return cursor.fetchone()[0]

def add_data(cursor, country, pc_gamer, console_gamer, mobile_gamer):
    cursor.execute("INSERT INTO Gamers (Country, PC, Console, Mobile) VALUES (?, ?, ?, ?)", (country, pc_gamer, console_gamer, mobile_gamer))
    return

def piechart_visual_number(pct, values):
    number_millions = int(pct / 100.*np.sum(values))
    return "{:.1f}%\n({:d}M)".format(pct, number_millions)
