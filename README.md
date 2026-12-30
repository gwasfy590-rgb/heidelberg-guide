# Heidelberg Guide 🏰
Trilingual (Arabic, German, English) guide to historic places in Heidelberg, built with Python and Streamlit, with an optional AI tour guide (Claude API). Developed with AI assistance.

## Funktionen
Karte, 10 Sehenswürdigkeiten, Routen über Google Maps, drei Sprachen, KI-Guide.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## AI guide
Create `.streamlit/secrets.toml` (never commit it):

    ANTHROPIC_API_KEY = "your-key"
