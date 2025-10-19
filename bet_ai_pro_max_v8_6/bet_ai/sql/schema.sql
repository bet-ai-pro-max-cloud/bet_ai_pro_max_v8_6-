CREATE TABLE IF NOT EXISTS teams(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT UNIQUE);
CREATE TABLE IF NOT EXISTS matches(id INTEGER PRIMARY KEY AUTOINCREMENT,date TEXT,home_team_id INTEGER,away_team_id INTEGER,league TEXT);
CREATE TABLE IF NOT EXISTS stats(id INTEGER PRIMARY KEY AUTOINCREMENT,match_id INTEGER NOT NULL,minute INTEGER NOT NULL,
  home_attacks INTEGER DEFAULT 0,away_attacks INTEGER DEFAULT 0,home_shots INTEGER DEFAULT 0,away_shots INTEGER DEFAULT 0,
  home_corners INTEGER DEFAULT 0,away_corners INTEGER DEFAULT 0,xg_home REAL DEFAULT 0.0,xg_away REAL DEFAULT 0.0,
  goal_home INTEGER DEFAULT 0,goal_away INTEGER DEFAULT 0, FOREIGN KEY(match_id) REFERENCES matches(id));
CREATE TABLE IF NOT EXISTS channels(id INTEGER PRIMARY KEY AUTOINCREMENT,username TEXT UNIQUE NOT NULL, title TEXT, weight REAL DEFAULT 1.0);
CREATE TABLE IF NOT EXISTS channel_signals(id INTEGER PRIMARY KEY AUTOINCREMENT,channel_id INTEGER,message_id BIGINT,posted_at TEXT,
  match_name TEXT, market TEXT, coeff REAL, prediction TEXT, status TEXT DEFAULT 'PENDING', result TEXT, is_profitable INTEGER, roi REAL DEFAULT 0,
  UNIQUE(channel_id,message_id),
  FOREIGN KEY(channel_id) REFERENCES channels(id));
CREATE TABLE IF NOT EXISTS signals(id INTEGER PRIMARY KEY AUTOINCREMENT,match_id INTEGER,created_at TEXT,market TEXT,coeff REAL,
  total_confidence REAL, ai_confidence REAL, visual_confidence REAL, channel_confidence REAL, source TEXT, image_path TEXT, details TEXT);
CREATE TABLE IF NOT EXISTS panamatch(id INTEGER PRIMARY KEY AUTOINCREMENT, created_at TEXT, legs TEXT, combo_coeff REAL, confidence REAL, entry_window TEXT);
