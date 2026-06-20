import sqlite3

conn = sqlite3.connect("data/tracker.db", check_same_thread=False)

cursor = conn.cursor()

# Projects table
cursor.execute("""
CREATE TABLE IF NOT EXISTS projects(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    status TEXT,
    start_date TEXT,
    deadline TEXT,
    priority TEXT,
    progress INTEGER,
    technologies TEXT,
    github_link TEXT,
    notes TEXT
)
""")

# Daily logs table
cursor.execute("""
CREATE TABLE IF NOT EXISTS daily_logs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    log_date TEXT,
    coding_hours REAL,
    leetcode_solved INTEGER,
    git_commits INTEGER,
    skill_learned TEXT
)
""")

conn.commit()


# ---------------- PROJECT FUNCTIONS ----------------

def add_project(name, status, start_date, deadline,
                priority, progress, technologies,
                github_link, notes):

    cursor.execute("""
    INSERT INTO projects
    (name, status, start_date, deadline,
    priority, progress, technologies,
    github_link, notes)

    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, status, start_date, deadline,
          priority, progress, technologies,
          github_link, notes))

    conn.commit()


def get_projects():

    cursor.execute("SELECT * FROM projects")

    return cursor.fetchall()


# ---------------- DAILY LOG FUNCTIONS ----------------

def add_daily_log(log_date, coding_hours,
                  leetcode_solved,
                  git_commits,
                  skill_learned):

    cursor.execute("""
    INSERT INTO daily_logs
    (log_date, coding_hours,
    leetcode_solved,
    git_commits,
    skill_learned)

    VALUES (?, ?, ?, ?, ?)
    """, (log_date, coding_hours,
          leetcode_solved,
          git_commits,
          skill_learned))

    conn.commit()


def get_daily_logs():

    cursor.execute("SELECT * FROM daily_logs")

    return cursor.fetchall()