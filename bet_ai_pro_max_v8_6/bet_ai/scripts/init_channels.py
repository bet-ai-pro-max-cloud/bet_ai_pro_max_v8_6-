from sqlalchemy import text
from bet_ai.visual_mind.db import SessionLocal
from bet_ai.channels.constants import CHANNELS
def main():
    with SessionLocal() as s:
        for uname in CHANNELS:
            s.execute(text("INSERT OR IGNORE INTO channels(username,title,weight) VALUES(:u,:t,1.0)"),{'u':uname,'t':uname})
        s.commit()
    print(f'Initialized {len(CHANNELS)} channels.')
if __name__=='__main__': main()
