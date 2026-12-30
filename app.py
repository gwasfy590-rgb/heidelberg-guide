"""Heidelberg Guide: a trilingual Streamlit app with an optional AI guide."""
import pandas as pd
import streamlit as st
from places import PLACES

UI = {
 "ar": {"title": "معالم هايدلبرج التاريخية", "pick": "اختر مكاناً", "go": "الطريق", "ticket": "التذكرة", "walk": "مشي", "transit": "مواصلات", "ask": "اسأل المرشد الذكي", "nokey": "المرشد الذكي غير مفعّل (لا يوجد API key).", "error": "تعذر الحصول على رد. حاول لاحقاً.", "note": "الأسعار روجعت في 30/12/2026. إجابات الذكاء الاصطناعي قد تخطئ."},
 "de": {"title": "Historisches Heidelberg", "pick": "Ort wählen", "go": "Anfahrt", "ticket": "Eintritt", "walk": "Zu Fuß", "transit": "ÖPNV", "ask": "Frag den KI-Guide", "nokey": "KI-Guide nicht aktiviert (kein API-Schlüssel).", "error": "Keine Antwort erhalten. Bitte später erneut versuchen.", "note": "Preise Stand 30.12.2026. Die KI kann Fehler machen."},
 "en": {"title": "Historic Heidelberg", "pick": "Choose a place", "go": "Getting there", "ticket": "Ticket", "walk": "Walk", "transit": "Transit", "ask": "Ask the AI guide", "nokey": "AI guide is off (no API key).", "error": "Could not get an answer. Try again later.", "note": "Prices checked 30 Dec 2026. AI answers can be wrong."},
}
LANGS = {"العربية": "ar", "Deutsch": "de", "English": "en"}

st.set_page_config(page_title="Heidelberg Guide", page_icon="🏰")
lang = LANGS[st.sidebar.radio("Language / Sprache / اللغة", list(LANGS))]
t = UI[lang]
if lang == "ar":
    st.markdown("<style>.stMain{direction:rtl;text-align:right}</style>", unsafe_allow_html=True)

st.title(t["title"])
st.map(pd.DataFrame([{"lat": p[0], "lon": p[1]} for p in PLACES]), size=40)

i = st.selectbox(t["pick"], range(len(PLACES)), format_func=lambda n: PLACES[n][2][lang][0])
lat, lon, texts = PLACES[i]
name, info, way, ticket = texts[lang]
st.header(name)
st.write(info)
st.write(f"**{t['go']}:** {way}")
st.write(f"**{t['ticket']}:** {ticket}")
url = f"https://www.google.com/maps/dir/?api=1&destination={lat},{lon}&travelmode="
st.link_button(t["walk"], url + "walking")
st.link_button(t["transit"], url + "transit")

question = st.text_input(t["ask"], max_chars=300)
if question:
    try:
        key = st.secrets["ANTHROPIC_API_KEY"]
    except (KeyError, FileNotFoundError):
        st.info(t["nokey"])
    else:
        try:
            import anthropic
            reply = anthropic.Anthropic(api_key=key).messages.create(
                model="claude-haiku-5-5",
                max_tokens=600,
                system=f"You are a Heidelberg tour guide. Answer briefly in language '{lang}'. "
                       f"Say when you are unsure. Current place: {name}. {info} {way} {ticket}",
                messages=[{"role": "user", "content": question}],
            )
            st.write("".join(b.text for b in reply.content if b.type == "text"))
        except Exception:
            st.error(t["error"])

st.caption(t["note"])
