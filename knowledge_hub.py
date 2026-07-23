from storage import Storage

class KnowledgeHub :
    def __init__(self,filename):
        self.Storage = Storage(filename)
        self.file_save = self.Storage.load()
        if self.file_save :
            self.id = max([note["id"] for note in self.file_save])
        else :
            self.id = 0

    def is_empty(self):
        return not self.file_save
    
    def create_note(self,title, category, content):
        self.id += 1
 
        note = {
            "id" : self.id,
            "title" : title,
            "content" : content,
            "category" : category
        }

        self.file_save.append(note)
        self.save_notes()

    def delete_note(self,node):
        count = 0
        for i in self.file_save :
            if i["id"] == node :
                del self.file_save[count]
                self.save_notes()
                return True
            count += 1
        return False


    def get_all_notes(self):
        return self.file_save
        

    def save_notes(self):
        self.Storage.save(self.file_save)


    def get_note(self,node):
        for i in self.file_save :
            if i["id"] == node :
                return i
                
        return None

