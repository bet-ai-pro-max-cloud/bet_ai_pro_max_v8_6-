import pandas as pd
from sqlalchemy import text
from bet_ai.visual_mind.db import SessionLocal
def main():
    df=pd.read_csv(__file__.replace('load_sample_data.py','../data/sample_matches.csv'))
    with SessionLocal() as s:
        teams=sorted(set(df['home_team']).union(set(df['away_team'])))
        for t in teams: s.execute(text('INSERT OR IGNORE INTO teams(name) VALUES(:n)'),{'n':t})
        ids={r[1]:r[0] for r in s.execute(text('SELECT id,name FROM teams')).fetchall()}
        s.execute(text('INSERT OR IGNORE INTO matches(id,date,home_team_id,away_team_id,league) VALUES(1,:d,:h,:a,:l)'),
                  {'d':'2025-08-01','h':ids[df['home_team'].iloc[0]],'a':ids[df['away_team'].iloc[0]],'l':'Sample'})
        for _,r in df.iterrows():
            s.execute(text("""INSERT INTO stats(match_id,minute,home_attacks,away_attacks,home_shots,away_shots,home_corners,away_corners,xg_home,xg_away,goal_home,goal_away)
                              VALUES(1,:m,:ha,:aa,:hs,:as,:hc,:ac,:xh,:xa,:gh,:ga)"""),
                      {'m':int(r['minute']),'ha':int(r['home_attacks']),'aa':int(r['away_attacks']),'hs':int(r['home_shots']),'as':int(r['away_shots']),'hc':int(r['home_corners']),'ac':int(r['away_corners']),'xh':float(r['xg_home']),'xa':float(r['xg_away']),'gh':int(r['goal_home']),'ga':int(r['goal_away'])})
        s.commit()
    print('Sample data loaded.')
if __name__=='__main__': main()
