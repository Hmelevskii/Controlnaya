import sqlite3
from db import queries
from config import path_db


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.create_items)
    print('БД подключена')
    conn.commit()
    conn.close()


def add_item(name):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.insert_item, (name, ))
    conn.commit()
    item_id = cursor.lastrowid
    conn.close()
    return item_id


def update_item_status(item_id, status):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.update_item_status, (status, item_id))
    conn.commit()
    conn.close()

def delete_item(item_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.delete_item, (item_id, ))
    conn.commit()
    conn.close()

def get_items(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == 'all':
        cursor.execute(queries.select_items)

    elif filter_type == "completed":
        cursor.execute(queries.select_items_completed)

    elif filter_type == "uncompleted":
        cursor.execute(queries.select_items_uncompleted)

    items = cursor.fetchall()
    conn.close()
    return items

init_db()