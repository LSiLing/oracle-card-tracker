# 🔮 Oracle Card Day Spread Tracker

A web app for logging and analysing daily oracle card spreads, built with Python and Streamlit.

This app was created for personal use with **The Realest Oracle** and **The Classical Mythology Oracle** decks. The card data (`cards.csv`) has been excluded from this repository as the descriptions are based on the original booklet content and may be subject to copyright. Instructions for providing your own data are included below.

This is my sixth Python portfolio project, created during my self-directed learning process. While the theme is different from my previous data analysis projects, it covers many important areas relevant to data engineering and application development.

---

## What it does

- Saves a daily oracle card spread to a local SQLite database
- Displays card descriptions from both decks
- Performs NLP analysis on user conclusions: sentiment scoring, keyword extraction, and overall summary
- Allows the user to browse, filter, and manage spread history
- Provides a summary based on all recorded spreads

---

## Screenshots

![New Session](screenshots/new_session.png)
![History](screenshots/history.png)
![All Cards](screenshots/all_cards.png)
---

## Technologies used

| Area | Tools |
|---|---|
| Language | Python |
| UI | Streamlit |
| Database | SQLite |
| NLP | TextBlob, NLTK |
| Data handling | Pandas |
| Styling | CSS (inline via Streamlit markdown) |

---

## How to run

1. Clone the repository
2. Create a virtual environment and activate it
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Prepare your own `cards.csv` file with the following columns:
   ```
   card_name, card_description, card_deck
   ```
   The app expects two decks. Deck names must match exactly what is used in `app.py`.

5. Run the app:
   ```
   streamlit run app.py
   ```

---

## File structure

| File | Description |
|---|---|
| `app.py` | Main UI and Streamlit logic |
| `queries.py` | SQLite queries and data retrieval functions |
| `nlp.py` | Sentiment analysis, keyword extraction, summary generation |
| `create_db.py` | Database initialisation |
| `cards.csv` | ⚠️ Not included – see above |
| `oracle.db` | ⚠️ Not included – generated locally on first run |

---

## What I learned

This was my first project that required working across multiple files simultaneously and managing imports between them. Key challenges included:

- **Multi-file architecture** – structuring the project so that `create_db.py`, `queries.py`, `nlp.py` and `app.py` communicate correctly without circular imports
- **SQLite** – designing a relational database schema, writing JOIN queries, and managing connections properly (including using `@st.cache_resource` to avoid reopening the connection on every Streamlit rerender)
- **Streamlit rerenders** – understanding that Streamlit reruns the entire script on every interaction, which affects how state and data loading must be structured
- **NLP basics** – applying sentiment analysis with TextBlob and keyword extraction with NLTK POS tagging
- **Error handling** – dealing with edge cases such as empty databases, missing selections, and IndexErrors when querying empty DataFrames
- **UX design** – building a functional and visually consistent interface using Streamlit components and inline CSS

The most difficult part was integrating all the components and testing each part in context of the full app.

---

## Future development

- Add support for user-defined card decks (which would also eliminate the `cards.csv` issue)
- Integrate an external API for richer card interpretation
- Improve the summary and analysis to reflect active filters, not just the full database
- Explore deployment options for multi-user use

---

*Project created as part of a self-directed Python learning roadmap, April 2026.*
