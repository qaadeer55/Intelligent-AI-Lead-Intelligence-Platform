import sqlite3

conn = sqlite3.connect("leads.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS leads (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    lead_id TEXT UNIQUE,

    company_name TEXT,

    contact_person TEXT,

    email TEXT,

    phone TEXT,

    industry TEXT,

    country TEXT,

    company_size INTEGER,

    requested_service TEXT,

    project_description TEXT,

    estimated_budget REAL,

    preferred_cloud TEXT,

    lead_source TEXT,

    priority TEXT,

    business_category TEXT,

    lead_priority TEXT,

    priority_score INTEGER,

    workflow_status TEXT,

    processed_at TEXT,

    ai_summary TEXT,

    lead_quality TEXT,

    ai_recommendation TEXT,

    ai_status TEXT,

    ai_processed_at TEXT

)
""")

conn.commit()

conn.close()

print("Database created successfully.")