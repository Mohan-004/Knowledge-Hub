import json

class Storage :

    def __init__(self, filename) :
        self.filename = filename 


    def load(self) :

        try :
            with open(self.filename, "r") as notes :
                return json.load(notes)
            
        except FileNotFoundError :
            return []

    def save(self, note):

        with open(self.filename, "w") as notes :
            json.dump(note,notes)
