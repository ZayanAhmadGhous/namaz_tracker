import streamlit as st
import pandas as pd
import datetime
import random

# Motivational verses/hadith
MOTIVATIONS = [
    "Indeed, prayer prohibits immorality and wrongdoing. (Qur’an 29:45)",
    "The closest a servant is to his Lord is while he is in prostration. (Hadith, Muslim)",
    "Indeed, those who establish prayer and give zakah will have their reward with their Lord. (Qur’an 2:277)",
    "Guard strictly the five obligatory prayers, especially the middle prayer. (Qur’an 2:238)",
    "The key to Paradise is prayer; the key to prayer is wudu. (Hadith, Ahmad)"
]


if "tracker" not in st.session_state:
    st.session_state.tracker = pd.DataFrame(columns=["Date", "Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"])

tracker = st.session_state.tracker

st.title("🕌 Namaz Tracker")

# Tabs
tab1, tab2 = st.tabs(["📅 Daily Report", "📊 7-Day Report"])

# --- Tab 1: Daily (with date selection & editing) ---
with tab1:
    st.subheader("Daily Prayers Report")

    selected_date = st.date_input("📅 Select a date", datetime.date.today())


    if selected_date not in tracker["Date"].values:
        new_row = {"Date": selected_date, "Fajr": False, "Dhuhr": False, "Asr": False, "Maghrib": False, "Isha": False}
        tracker.loc[len(tracker)] = new_row


    st.markdown(f"### Prayers for {selected_date}")
    for prayer in ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]:
        current_value = tracker.loc[tracker["Date"] == selected_date, prayer].values[0]
        new_value = st.checkbox(prayer, value=current_value, key=f"{selected_date}-{prayer}")
        tracker.loc[tracker["Date"] == selected_date, prayer] = new_value

    # Progress bar
    prayers_today = tracker.loc[
        tracker["Date"] == selected_date, ["Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"]
    ].sum(axis=1).values[0]
    st.progress(prayers_today / 5.0)
    st.write(f"✅ {prayers_today}/5 prayers offered")

    # Motivation
    st.markdown("### 🌙 Motivation for Next Prayer")
    st.info(random.choice(MOTIVATIONS))

with tab2:
    st.subheader("Past 7 Days Report")
    tracker_sorted = tracker.sort_values("Date")
    last7 = tracker_sorted.tail(7)
    st.table(last7.set_index("Date").replace({True: "✔", False: "❌"}))
