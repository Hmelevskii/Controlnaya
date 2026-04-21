create_items = """ 
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        status INTEGER DEFAULT 0 
    ) 
 """

# CRUD CREATE - READ - UPDATE - DELETE 

# CREATE
insert_item = "INSERT INTO items (name) VALUES (?)"

# READ
select_items = 'SELECT id, name, status FROM items'

select_items_completed = 'SELECT id, name, status FROM items WHERE status = 1'

select_items_uncompleted = 'SELECT id, name, status FROM items WHERE status = 0'

# UPDATE 
update_item_status = 'UPDATE items SET status = ? WHERE id = ?'

# DELETE 
delete_item = 'DELETE FROM items WHERE id = ?'
  