import sqlite3
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Anti-Cheat", layout="wide")

st.title("Warden: Telemetry Dashboard")
st.subheader("Anti-Cheat System")
st.divider()

connection = sqlite3.connect("telemetry.db")

question_aim = "SELECT * FROM match_logs WHERE kills > 31 AND accuracy > 80 ORDER BY accuracy DESC"
df_aim = pd.read_sql_query(question_aim, connection)

question_speed = "SELECT * FROM match_logs WHERE distance_walked > 8000 ORDER BY distance_walked DESC"
df_speed = pd.read_sql_query(question_speed, connection)

question_chat = "SELECT * FROM match_logs WHERE chat_warnings > 3 ORDER BY chat_warnings DESC"
df_chat = pd.read_sql_query(question_chat, connection)

connection.close()

left_col, middle_col, right_col = st.columns(3)

with left_col:
    st.error(f"Suspected of Aimbotting ({len(df_aim)}) players")
    st.dataframe(df_aim, use_container_width=True)

with middle_col:
    st.error(f"Suspected of Toxicity ({len(df_chat)}) players")
    st.dataframe(df_chat, use_container_width=True)

with right_col:
    st.error(f"Suspected of Speedhacking ({len(df_speed)}) players")
    st.dataframe(df_speed, use_container_width=True)

st.divider()

st.write("Comparison of accuracy of shooting (Aimbot users)")
st.bar_chart(df_aim.set_index("player_id")["accuracy"])