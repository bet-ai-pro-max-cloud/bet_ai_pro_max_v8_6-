import json, datetime
from sqlalchemy import text
from bet_ai.visual_mind.db import SessionLocal
def build_top_expresses(limit_signals:int=50, top:int=3):
    with SessionLocal() as s:
        rows=s.execute(text("""SELECT match_id, market, coeff, total_confidence 
                               FROM signals ORDER BY total_confidence DESC, coeff DESC LIMIT :n"""),{'n':limit_signals}).fetchall()
        picks=[dict(match_id=r[0],market=r[1],coeff=float(r[2]),conf=float(r[3])) for r in rows]
        if not picks: return []
        # простая группировка по top-3
        step=max(1, len(picks)//top)
        bundles=[picks[i:i+step][:3] for i in range(0, len(picks), step)][:top]
        results=[]
        for legs in bundles:
            combo=1.0; conf=0.0
            for l in legs: combo*=l['coeff']; conf+=l['conf']
            conf/=len(legs)
            results.append({'created_at':datetime.datetime.utcnow().isoformat(),'legs':legs,'combo_coeff':round(combo,2),'confidence':round(conf,1),'entry_window':'до 35′, если активно'})
        # save
        for r in results:
            s.execute(text('INSERT INTO panamatch(created_at,legs,combo_coeff,confidence,entry_window) VALUES(:t,:l,:c,:p,:w)'),
                      {'t':r['created_at'],'l':json.dumps(r['legs'],ensure_ascii=False),'c':r['combo_coeff'],'p':r['confidence'],'w':r['entry_window']})
        s.commit()
        return results
