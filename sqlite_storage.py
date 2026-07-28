import sqlite3

class SQLiteStorage :

    def __init__(self,database_name):
        self.database_name = database_name
        self.create_table()

    def create_table(self):
        connection = sqlite3.connect(self.database_name)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            category TEXT NOT NULL)
        """)



        connection.commit()
        connection.close()

    def insert_note(self,title,category,content):
        connection = sqlite3.connect(self.database_name)

        cursor = connection.execute("""
            INSERT INTO notes( title, category, content)
            values (?, ?, ?)
        """,
        (title, category, content))

        connection.commit()
        new_id = cursor.lastrowid
        connection.close()
        return new_id

    def get_all_notes(self) :
        connection = sqlite3.connect(self.database_name)
        connection.row_factory = sqlite3.Row
        cursor = connection.execute("""
            select * from notes
        """)



        rows = cursor.fetchall()
        connection.close()
        return [dict(row) for row in rows]

    def get_note(self,note_id):

        connection = sqlite3.connect(self.database_name)
        connection.row_factory = sqlite3.Row
        cursor = connection.execute("""SELECT * from notes where id = ? """,(note_id, ))
        

        row = cursor.fetchone()

        connection.close()
        if row is None :
            return None
        return dict(row)

    def delete_note(self,note_id) :

        connection = sqlite3.connect(self.database_name)

        cursor = connection.execute("delete from notes where id = ?",(note_id, ))

        deleted = cursor.rowcount > 0
        connection.commit()
        connection.close()

        return deleted

    def update_note(self, id, title = None, category = None, content =  None):

        connection = sqlite3.connect(self.database_name)

        note = self.get_note(id)
        if note is None:
            return False
        if title is None :
            title = note["title"]
        if category is None :
            category = note["category"]
        if content is None :
            content = note["content"]

        cursor = connection.execute("""
                UPDATE notes
                SET title = ?, category = ?, content = ?
                WHERE id = ?
            """,(title, category, content,id))

        updated = cursor.rowcount > 0
        connection.commit()
        connection.close()
        return updated




if __name__ == "__main__":
    storage = SQLiteStorage("knowledge_hub.db")
    print("Database created successfully!")
