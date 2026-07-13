import sqlite3
def get_connection(database_path: str="data/transactions.db")->sqlite3.Connection:
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    return connection