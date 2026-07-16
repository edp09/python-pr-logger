import sqlite3

class DataBase:
    def __init__(self):
        self.con = sqlite3.connect("prlogger.db")
        self.cur = self.con.cursor()

        self.cur.execute('''CREATE TABLE IF NOT EXISTS prlogger(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    exercise TEXT,
                    weight Real,
                    reps INTEGER,
                    date TEXT,
                    notes TEXT
                    )''')
    
    def is_empty(self):
        self.cur.execute("SELECT * FROM prlogger")
        empty = self.cur.fetchone()

        if empty is None:
            return True
        else:
            return False


    def pr_exists(self, pr):
        self.cur.execute("SELECT * FROM prlogger WHERE id = ?", (pr,))
        result = self.cur.fetchone()

        if result is None:
            return False
        else:
            return True
        

    def add_pr(self, exercise, weight, reps, date, notes):
        self.cur.execute('''
                    INSERT INTO prlogger (exercise, weight, reps, date, notes)
                    VALUES (?, ?, ?, ?, ?)
        ''', (exercise, weight, reps, date, notes))
        self.con.commit()

    def get_all_prs(self):
        self.cur.execute("SELECT * FROM prlogger ORDER BY exercise DESC")
        rows = self.cur.fetchall()
        print("======= PR'S =======")
        for row in rows:
            print(f'''PR: {row[0]} | {row[4]}:
{row[1]}: {row[2]} Kg X{row[3]}  
Notes: {row[5]}
--------------------''')
            
    def delete(self, pr_to_delete):
        self.cur.execute('''
                        DELETE FROM prlogger
                        WHERE id = ?
        ''', (pr_to_delete,))
        self.con.commit()

    def edit(self, pr_to_edit, exercise, weight, reps, date, notes):
        self.cur.execute('''
                        UPDATE prlogger
                        SET exercise = ?, weight = ?, reps = ?, date = ?, notes = ?
                        WHERE id = ?

        ''', (exercise, weight, reps, date, notes, pr_to_edit))
        self.con.commit()

    def search(self, exercise_search):
        self.cur.execute('''SELECT * FROM prlogger
                         WHERE exercise LIKE ?
                         ORDER BY weight DESC''', (exercise_search,))
        rows = self.cur.fetchall()
        if rows:
            for row in rows:
                print(f'''====== {row[1]} ======
{row[2]} Kg X{row[3]} 
Date: {row[4]} 
Notes: {row[5]}
--------------------''')
        else:
            print("PR not found") 


    def close(self):
        self.con.close()