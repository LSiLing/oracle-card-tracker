from sqlite3 import IntegrityError

import streamlit as st
from create_db import create_table
from queries import (add_spread, get_all_cards, import_cards_from_csv,
                     get_card_id, get_connection, get_spreads_with_names,
                     get_card_frequency, conclusion_list, delete_history, delete_spread)
from nlp import analyze_sentiment, add_sentiment_label, get_keywords, generate_summary
import pandas as pd
from datetime import timedelta, date

connection, cursor = get_connection()
create_table(connection, cursor)
cards = get_all_cards()

if cards.empty:
    import_cards_from_csv()

tab1, tab2, tab3 = st.tabs(["New Session", "History"," All Cards" ])

with tab3:
    cards = get_all_cards()
    st.title("All Cards")
    st.markdown("[Jump to Classical Mythology ↓](#the-classical-mythology-oracle-cards)")
    st.subheader("The Realest Oracle cards")
    realest_oracle = cards[cards["card_deck"] == "The Realest Oracle"]
    search = st.text_input("Search for a card", key = "ro search")
    filtered_ro = realest_oracle[realest_oracle["card_name"].str.contains(search, case=False)]
    for index, row in filtered_ro.iterrows():
        with st.expander(row["card_name"]):
            desc = row["card_description"]
            parts = desc.split(". ", 1)
            st.markdown(
                f"<div style='padding: 10px; border-left: 3px solid #c9a84c;'><strong>{parts[0]}.</strong><br><br><em>{parts[1] if len(parts) > 1 else ''}</em></div>",
                unsafe_allow_html=True)

    st.subheader("The Classical Mythology Oracle cards")
    classical_mythology = cards[cards["card_deck"] == "Classical Mythology Oracle"]
    search = st.text_input("Search for a card", key = "cm search")
    filtered_cm = classical_mythology[classical_mythology["card_name"].str.contains(search, case=False)]
    for index, row in filtered_cm.iterrows():
        with st.expander(row["card_name"]):
            desc2 = row["card_description"]
            parts2 = desc2.split(". ", 1)
            st.markdown(
                f"<div style='padding: 10px; border-left: 3px solid #c9a84c;'><strong>{parts2[0]}.</strong><br><br><em>{parts2[1] if len(parts2) > 1 else ''}</em></div>",
                unsafe_allow_html=True)
with tab1:
    st.title("New Session")
    st.write("Select one card from each deck to compose your spread. The Mythology card sets the archetypal energy, the Oracle card brings the concrete message.")
    st.subheader("Card 1")
    ro_option = st.selectbox("Choose a card from The Realest Oracle deck", realest_oracle["card_name"], index = None)
    if ro_option is not None:
        desc = realest_oracle[realest_oracle["card_name"] == ro_option]["card_description"].values[0]
        parts = desc.split(". ", 1)
        st.markdown(
            f"<div style='padding: 10px; border-left: 3px solid #c9a84c;'><strong>{parts[0]}.</strong><br><br><em>{parts[1] if len(parts) > 1 else ''}</em></div>",
            unsafe_allow_html=True)
    st.subheader("Card 2")
    cm_option = st.selectbox("Choose a card from The Classical Mythology Oracle deck", classical_mythology["card_name"], index = None)
    if cm_option is not None:
        desc = classical_mythology[classical_mythology["card_name"] == cm_option]["card_description"].values[0]
        parts = desc.split(". ", 1)
        st.markdown(
            f"<div style='padding: 10px; border-left: 3px solid #c9a84c;'><strong>{parts[0]}.</strong><br><br><em>{parts[1] if len(parts) > 1 else ''}</em></div>",
            unsafe_allow_html=True)
    d = st.date_input("Select the date your spread is for", date.today())
    conclusion = st.text_area("Enter your conclusion:")
    button = st.button("Save")
    if button:
        if ro_option is None or cm_option is None:
            st.error("Please select both cards")
        else:
            card_1_id = get_card_id(ro_option)
            card_2_id = get_card_id(cm_option)
            if conclusion == "":
                st.warning("Adding a conclusion enables deeper analysis.")
            else:
                try:
                    add_spread(d, card_1_id, card_2_id, conclusion, analyze_sentiment(conclusion))
                    st.success("Spread saved to history")
                except IntegrityError:
                    st.warning("A spread for this date already exists.")
with tab2:
    left,right = st.columns([4, 1])
    with right.popover("Remove History"):
        st.write("Are you sure?")
        if st.button("Yes, delete"):
            delete_history()

    st.title("Spread History")
    st.write("Here you can see all your spreads from the past")
    st.markdown("[Jump to the Summary ↓](#summary)")
    spreads = get_spreads_with_names()
    filter1 = st.selectbox("Filter by card",["All"] + cards["card_name"].tolist())
    if filter1 == "All":
        pass
    else:
        spreads = spreads[(spreads["oracle_card"] == filter1) | (spreads["mythology_card"] == filter1)]
    d1 = date.today() - timedelta(days=7)
    d2 = date.today()
    spreads["date"] = pd.to_datetime(spreads["date"])

    filter2 = st.date_input("Choose time range", value = (d1, d2))
    checkbox = st.checkbox("Show all dates")
    if checkbox:
        pass
    else:
        try:
            start, end = filter2
            spreads = spreads[(spreads["date"] >= pd.Timestamp(start)) & (spreads["date"] <= pd.Timestamp(end))]
        except ValueError:
            pass
    if spreads.empty:
        if filter1 != "All":
            st.warning("The card is not in the spread history")
        else:
            st.warning("Your spread history is empty")

    spreads["sentiment_label"] = spreads["sentiment"].apply(add_sentiment_label)
    for index, row in spreads.iterrows():
        with st.expander(f"{row['date']} | {row['oracle_card']} | {row['mythology_card']}"):
            st.write("Card 1:", row["oracle_card"])
            st.write(cards[cards["card_name"] == row["oracle_card"]]["card_description"].values[0])
            st.write("Card 2:", row["mythology_card"])
            st.write(cards[cards["card_name"] == row["mythology_card"]]["card_description"].values[0])
            st.write("Conclusion:", row["conclusion"])
            st.write("Sentiment:", row["sentiment_label"])
            if st.button("Delete", key=f"delete_{row['spread_id']}"):
                delete_spread(row["spread_id"])
                st.rerun()

    frequency = get_card_frequency()
    c_list = conclusion_list()
    all_keywords = [word for text in c_list for word in get_keywords(text) if word.isalpha()]
    st.subheader("Summary")
    st.caption("Summary is based on all spreads, regardless of filters.")
    if not spreads.empty:
        summary = generate_summary(spreads, all_keywords, frequency)
        if summary == "":
            st.warning("No spread found")
        else:
            st.info(summary)
            if len(spreads) < 15:
                st.warning("For best results, add at least 15 spreads. Your insights will become more accurate over time.")