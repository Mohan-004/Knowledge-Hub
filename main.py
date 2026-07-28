from knowledge_hub import KnowledgeHub

print("Welcome to Knowledge Hub\n")
Notes = KnowledgeHub("knowledge_hub.db")

while True :
  print("\n\tMenu:")
  print("\n1.Create Note\n2.View Specific Note\n3.View All Notes\n4.Delete Note\n5.Update a Note\n6.Exit")

  try :
    choice = int(input("\nEnter your choice : "))

    if choice <= 0 or choice > 6 :
      print("\nInvalid choice !")

    elif choice == 1 :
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

      id = Notes.create_note(title, category, content)
      print(f"note created for {id} successfully!")

    elif choice == 2 :
      if Notes.is_empty() :
            print("\nNo notes available to view!")
            continue
      
      while True :
          try :
              node = int(input("\nEnter a note id to view : "))
              if node <= 0:
                  print("\nInvalid input!")
                  continue
              break
          except ValueError :
              print("\nInvalid input!")
      note = Notes.get_note(node)

      if note is None :
            print("\nNote not found!")
      else :
            print()
            print(f"id : {note["id"]}")
            print(f"title : {note["title"]}")
            print(f"category : {note["category"]}")
            print(f"content :-\n{note["content"]}")

    elif choice == 3 :
      notes = Notes.get_all_notes()
      if notes:
            print("\nID\t\tTITLE\t\tCATEGORY")
            print("--------------------------------------------")
            for i in notes :
                print(f"{i["id"]}\t\t{i["title"]}\t\t{i["category"]}")
      else :
            print("\nNotes not found!")

    elif choice == 4 :
      if Notes.is_empty() :
        print("\nNo notes available to delete!")
        continue

      while True :
          try :
              node = int(input("\nEnter a note id to delete : "))
              if node <= 0 :
                  print("\nInvalid input!")
                  continue
              break
          except ValueError :
              print("\nInvalid input!")
      if Notes.delete_note(node) :
            print("\nNote Deleted successfully!")

      else :
            print("\nNote not found to Delete!")

    elif choice == 5 :
        id = int(input("\nEnter a id to update : "))
        note = Notes.get_note(id)
        if not note :
            print("\nInvalid Id !")
        else :
            print("\nEnter details or leave blank if update not required !")
            title = input("\nEnter new title or blank : ")
            if title == "":
                title = None
            category = input("\nEnter new category or blank : ")
            if category == "":
                category = None
            lines = []
            print("\nEnter your content\n\nEnter \"$\" when done")
            while True :
                line = input()
                if line == "$" :
                    break
                lines.append(line)
            content = "\n".join(lines)
            if content.strip == "" :
                content = None
            status = Notes.update_note(id, title, category, content)
            if status :
                print("\nUpdated successfully!")
            else :
                print("\nUpdate not succeeded!")


    elif choice == 6 :
      print("\nExited successfully!")
      break

  except ValueError:
    print("\nInvalid choice!")

