import numpy as np, pandas as pd
from sqlalchemy import text
from bet_ai.visual_mind.db import SessionLocal
def pressure_row(r):
    return r['home_attacks'] + 1.5*r['home_shots'] + 2.0*r['xg_home'], r['away_attacks'] + 1.5*r['away_shots'] + 2.0*r['xg_away']
def rolling_probs(df: pd.DataFrame) -> pd.DataFrame:
    df=df.sort_values('minute').copy()
    df['p_home'], df['p_away'] = zip(*df.apply(pressure_row, axis=1))
    df['p_total'] = df['p_home'] + df['p_away']
    # Нормализованная вероятность (демо)
    maxp = max(1.0, df['p_total'].max())
    df['prob_btts'] = (df['p_total']/maxp*0.5 + (df['xg_home']+df['xg_away'])).clip(0,1)
    df['prob_o25'] = (df['prob_btts']*0.9 + (df['home_shots']+df['away_shots'])/20.0).clip(0,1)
    return df[['minute','p_home','p_away','p_total','prob_btts','prob_o25']]
def optimal_entry_minute(df_probs: pd.DataFrame, threshold: float = 0.68) -> int:
    cand = df_probs[df_probs['prob_btts']>=threshold]
    if cand.empty: return int(df_probs['minute'].median())
    return int(cand.iloc[0]['minute'])
def analyze_match(match_id:int) -> dict:
    with SessionLocal() as s:
        df = pd.read_sql(text('SELECT * FROM stats WHERE match_id=:m ORDER BY minute'), s.bind, params={'m':match_id})
    if df.empty: return {'match_id':match_id,'points':[],'opt_btts':None,'opt_o25':None}
    probs = rolling_probs(df)
    opt = optimal_entry_minute(probs, 0.68)
    opt_o25 = optimal_entry_minute(probs.rename(columns={'prob_o25':'prob_btts'}), 0.65)
    pts = probs.to_dict(orient='records')
    return {'match_id':match_id,'points':pts,'opt_btts':opt,'opt_o25':opt_o25}
def ascii_sparkline(points, width=30, key='prob_btts'):
    if not points: return ''
    vals=[p[key] for p in points]
    mn,mx=min(vals),max(vals)
    if mx-mn<1e-6: mx=mn+1e-6
    # normalize 0..1
    norm=[(v-mn)/(mx-mn) for v in vals]
    blocks=' ▁▂▃▄▅▆▇█'
    out=''
    step=max(1,int(len(norm)/width))
    for i in range(0,len(norm),step):
        k=int(round(norm[i]* (len(blocks)-1)))
        out+=blocks[k]
    return out
