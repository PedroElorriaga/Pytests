import sqlite3


def save_user(username, password):
    connection = sqlite3.connect('user.db')
    cursor = connection.cursor()
    cursor.execute(
        'INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
    connection.commit()
    connection.close()
