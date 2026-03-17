import sqlite3

class Database:
    def __init__(self, db_name='breathe30.db'):
        self.connection = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        with self.connection:
            self.connection.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY,
                    name TEXT,
                    cigarettes_per_day INTEGER,
                    start_date TEXT
                )
            ''')

    def add_user(self, name, cigarettes_per_day):
        with self.connection:
            self.connection.execute('''
                INSERT INTO users (name, cigarettes_per_day, start_date)
                VALUES (?, ?, datetime('now'))
            ''', (name, cigarettes_per_day))

    def get_user_data(self):
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM users ORDER BY id DESC LIMIT 1')
        return cursor.fetchone()  # Возвращает последние данные пользователя

    def close(self):
        self.connection.close()
