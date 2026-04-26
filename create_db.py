import sqlite3
import streamlit as st

@st.cache_resource
def get_connection():

    connection = sqlite3.connect('oracle.db')
    cursor = connection.cursor()

    return connection, cursor

def create_table(connection, cursor):

    command1 = ''' CREATE TABLE IF NOT EXISTS cards(card_id INTEGER PRIMARY KEY, card_name TEXT, card_description TEXT, card_deck TEXT)'''
    cursor.execute(command1)

    command2 = '''CREATE TABLE IF NOT EXISTS spreads(spread_id INTEGER PRIMARY KEY, date TEXT UNIQUE , card_1 INTEGER, card_2 INTEGER, conclusion TEXT, sentiment REAL, FOREIGN KEY(card_1) REFERENCES cards(card_id)
    , FOREIGN KEY(card_2) REFERENCES cards(card_id))'''
    cursor.execute(command2)

    connection.commit()

