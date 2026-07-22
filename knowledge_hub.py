class KnowledgeHub :
    def __init__(self):
        self.id = 0
        self.file_save =[]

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

    def delete_note(self,node):
        count = 0
        for i in self.file_save :
            if i["id"] == node :
                del self.file_save[count]
                f = 1
            count += 1

        if not f :
            print("\nNote not found!")


    def view_all_notes(self):
        if not len(self.file_save) :
            print("\nNo notes available to view!")
            return
        print("\nID\t\tTITLE\t\tCATEGORY")
        print("------------------------------------")
        for i in self.file_save :
            print(f"\n{i["id"]}\t\t{i["title"]}\t\t{i["category"]}")


    def view_specific_note(self,node):
        
        f = 0
        for i in self.file_save :
            if i["id"] == node :
                f = 1
                print()
                print(f"id : {i["id"]}")
                print(f"title : {i["title"]}")
                print(f"category : {i["category"]}")
                print(f"content :-\n{i["content"]}")
        if not f :
            print("\nNote not found!")

