from sqlite_storage import SQLiteStorage

class KnowledgeHub :
    def __init__(self,filename):
        self.storage = SQLiteStorage(filename)

    def is_empty(self):
        return self.storage.get_all_notes() == []
    
    def create_note(self,title, category, content):
            return self.storage.insert_note(title, category, content)

    def delete_note(self,note_id):
        return self.storage.delete_note(note_id)


    def get_all_notes(self):
        return self.storage.get_all_notes()
        
    def get_note(self,note_id):
        return self.storage.get_note(note_id)

    def update_note(self,id, title=None, category=None, content = None) :
         return self.storage.update_note(id, title, category, content)

