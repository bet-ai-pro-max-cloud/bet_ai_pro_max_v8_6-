import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from sqlalchemy import text
from bet_ai.visual_mind.db import SessionLocal
from bet_ai.entry.analyzer import analyze_match
st.set_page_config(page_title='Bet-AI PRO MAX v8.6', layout='wide')
st.title('Bet-AI PRO MAX v8.6 — Entry Graph Visualizer + Panamatch')
tab1, tab2 = st.tabs(['Entry Analyzer', 'Panamatch Expresses'])
with tab1:
    mid = st.number_input('match_id', min_value=1, value=1, step=1)
    rep = analyze_match(mid)
    pts = rep['points']
    if not pts:
        st.info('Нет данных по матчу. Загрузите stats.')
    else:
        df = pd.DataFrame(pts)
        # Вероятность BTTS по минутам
        plt.figure()
        plt.plot(df['minute'], df['prob_btts'])
        plt.axvline(rep['opt_btts'])
        plt.xlabel('Минута'); plt.ylabel('P(BTTS)'); st.pyplot(plt.gcf())
        # Вероятность Over2.5
        plt.figure()
        plt.plot(df['minute'], df['prob_o25'])
        plt.axvline(rep['opt_o25'])
        plt.xlabel('Минута'); plt.ylabel('P(Over 2.5)'); st.pyplot(plt.gcf())
        st.subheader('Таблица показателей')
        st.dataframe(df[['minute','p_home','p_away','p_total','prob_btts','prob_o25']], use_container_width=True)
with tab2:
    with SessionLocal() as s:
        ex = pd.read_sql(text('SELECT created_at, combo_coeff, confidence, entry_window FROM panamatch ORDER BY id DESC LIMIT 20'), s.bind)
    st.dataframe(ex, use_container_width=True)
