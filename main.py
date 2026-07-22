class KnowledgeHub :
  def __init__(self):
    self.id = 0
    self.file_save =[]

  def create_note(self):
    self.id += 1

    title = ""
    while True :
      title = input("\nEnter a title : ")
      if not title :
        print("\nTitle should not be empty!")
        continue
      break

    category = ""
    while True :
      category = input("\nEnter a category : ")
      if not category :
        print("\nCategory should not be empty!")
        continue
      break

    lines = []
    print("\nEnter your content\n\nEnter \"$\" when done")
    while True :
      line = input()
      if line == "$" :
        break
      lines.append(line)
    content = "\n".join(lines)

    note = {
        "id" : self.id,
        "title" : title,
        "content" : content,
        "category" : category
    }

    self.file_save.append(note)

  def delete_note(self):
    if not len(self.file_save) :
      print("\nNo notes available to delete!")
      return
    f = 0
    while True :
      try :
        node = int(input("\nEnter a note id to delete : "))
        if node < 0 :
          print("\nInvalid input!")
          continue
        break
      except ValueError :
        print("\nInvalid input!")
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


  def view_specific_note(self):
    if not len(self.file_save) :
      print("\nNo notes available to view!")
      return
    f = 0
    while True :
      try :
        node = int(input("\nEnter a node id to view : "))
        if node < 0:
          print("\nInvalid input!")
          continue
        break
      except ValueError :
        print("\nInvalid input!")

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



print("Welcome to Knowledge Hub\n")
Notes = KnowledgeHub()
# try :
#   filename = input("Enter a filename to load any saves : ")
#   with open(filename, "r") as file :
#     Notes.file_save = json.load(file)
#     Notes.id = len(Notes.file_save)

# except :
#   print("\nNo file exists withe that name !")

while True :
  print("\n\tMenu:")
  print("\n1.Create Note\n2.View Specific Note\n3.View All Notes\n4.Delete Note\n5.Exit")

  try :
    choice = int(input("\nEnter your choice : "))

    if choice <= 0 or choice > 5 :
      print("\nInvalid choice !")

    elif choice == 1 :
      Notes.create_note()

    elif choice == 2 :
      Notes.view_specific_note()

    elif choice == 3 :
      Notes.view_all_notes()

    elif choice == 4 :
      Notes.delete_note()

    elif choice == 5 :
      print("\nExited successfully!")
      break

  except ValueError:
    print("\nInvalid choice!")

