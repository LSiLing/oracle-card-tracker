from create_db import get_connection
import pandas as pd

def add_card(card_name, card_description, card_deck):
    connection, cursor = get_connection()

    query = ("INSERT INTO cards (card_name, card_description, card_deck) "
           "VALUES (?, ?, ?)")
    cursor.execute(query, (card_name, card_description, card_deck))

    connection.commit()

def import_cards_from_csv():
    cards = pd.read_csv("cards.csv")
    for index, row in cards.iterrows():
        add_card(row["card_name"], row["card_description"], row["card_deck"])


def add_spread(date, card_1, card_2, conclusion, sentiment):
    connection, cursor = get_connection()
    query = ("INSERT INTO spreads (date, card_1, card_2, conclusion, sentiment) "
           "VALUES (?, ?, ?, ?, ?)")
    cursor.execute(query, (date, card_1, card_2, conclusion, sentiment))
    connection.commit()

def get_all_cards():
    connection, cursor = get_connection()
    query = "SELECT * FROM cards"
    cards = pd.read_sql(query, connection)
    return cards

def get_card_id(card_name):
    connection, cursor = get_connection()
    query = "SELECT card_id FROM cards WHERE card_name = ?"
    card_id = pd.read_sql(query, connection, params=(card_name,))
    return int(card_id["card_id"].iloc[0])

def get_spreads_with_names():
    connection, cursor = get_connection()
    query = ("SELECT spreads.date, c1.card_name AS oracle_card, spreads.conclusion, c2.card_name AS mythology_card, spreads.sentiment, spreads.spread_id "
             "FROM spreads JOIN cards AS c1 ON spreads.card_1 = c1.card_id "
             "JOIN cards AS c2 ON spreads.card_2 = c2.card_id")
    spreads_with_names = pd.read_sql(query, connection)
    return spreads_with_names

def get_card_frequency():
    connection, cursor = get_connection()
    query = ("SELECT cards.card_name, COUNT(*)  FROM (SELECT card_1 FROM spreads UNION "
             "SELECT card_2 FROM spreads) JOIN cards ON card_1 = cards.card_id "
             "GROUP BY cards.card_name")
    card_frequency = pd.read_sql(query, connection)
    return card_frequency

def conclusion_list():
    connection, cursor = get_connection()
    query = "SELECT conclusion FROM spreads"
    conclusions = pd.read_sql(query, connection)
    c_list = conclusions["conclusion"].tolist()
    return c_list

def get_dates():
    connection, cursor = get_connection()
    query = ("SELECT date FROM spreads"
             " ORDER BY date")
    dates = pd.read_sql(query, connection)
    date_list = dates["date"].to_list()
    return date_list

def delete_history():
    connection, cursor = get_connection()
    query = '''DELETE FROM spreads'''
    cursor.execute(query)
    connection.commit()

def delete_spread(spread_id):
    connection, cursor = get_connection()
    query = '''DELETE FROM spreads WHERE spread_id = ?'''
    cursor.execute(query, (spread_id,))
    connection.commit()
