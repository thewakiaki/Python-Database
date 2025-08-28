import matplotlib
import matplotlib.pyplot as plt
import sqlite3
import database_func
import streamlit as st

connection = sqlite3.connect('Gamer Distribution By Platform.db')

db_binder = connection.cursor()

db_binder.execute('CREATE TABLE IF NOT EXISTS Gamers (id INTEGER PRIMARY KEY, Country TEXT, PC INTEGER, Console INTEGER, Mobile INTEGER)')
db_binder.execute("INSERT INTO Gamers (Country, PC, Console, Mobile) VALUES ('global', 1860, 629, 3250)")

connection.commit()

db_binder.execute("PRAGMA table_info(Gamers)")
columns = [column[1] for column in db_binder.fetchall()]
sectors = list(columns)

running = 'y'

while(running == 'y'):
    choice = int(input("Enter 1 to search for data or enter 2 to add data: "))
    
    if(choice == 2):
        country = input("Please enter the country name, global, or continent you would like to add the data for:  ").lower()
        data = list(map(int, input("Please enter in millions the number of PC, Console and Mobile gamers in this order separated by a space: ").split()))
        database_func.add_data(db_binder, country, data[0], data[1], data[2])
        connection.commit()
        
    else:
        country = input("What country would you like to look at data for (enter global for global data)?:").lower()

        if(database_func.check_query(country, db_binder)):
            db_binder.execute("SELECT * FROM Gamers WHERE Country = ?", (country,))
            searched_row = db_binder.fetchone()

            exp = (0.05, 0.05, 0.05)
            
            figure, axis = plt.subplots()
            axis.pie(searched_row[2:], labels=sectors[2:], explode=exp, autopct=lambda pct: database_func.piechart_visual_number(pct, searched_row[2:]),
    startangle=90)
            axis.set_title(country.capitalize() + ' Gamer Distribution in Millions by Platform (2025)')
            axis.legend(title='Platforms', bbox_to_anchor=(1.01, 0.6), borderaxespad=0)
            axis.axis('equal')
            
            st.pyplot(figure)
            
        else:
            print('Data does not exist for that query')
            
    running = input('Would you like to do another operation? (y = Yes | n = No): ').lower()