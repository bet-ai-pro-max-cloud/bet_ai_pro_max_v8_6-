from sqlalchemy import text
from bet_ai.visual_mind.db import engine
def main():
    with engine.begin() as conn:
        with open('bet_ai/sql/schema.sql','r',encoding='utf-8') as f:
            conn.exec_driver_sql(f.read())
    print('DB initialized.')
if __name__=='__main__': main()
