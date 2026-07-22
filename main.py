from knowledge_hub import KnowledgeHub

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

      Notes.create_note(title, category, content)

    elif choice == 2 :
      if Notes.is_empty() :
            print("\nNo notes available to view!")
            continue
      
      while True :
          try :
              node = int(input("\nEnter a node id to view : "))
              if node < 0:
                  print("\nInvalid input!")
                  continue
              break
          except ValueError :
              print("\nInvalid input!")
      Notes.view_specific_note(node)

    elif choice == 3 :
      Notes.view_all_notes()

    elif choice == 4 :
      if Notes.is_empty() :
        print("\nNo notes available to delete!")
        continue

      while True :
          try :
              node = int(input("\nEnter a note id to delete : "))
              if node < 0 :
                  print("\nInvalid input!")
                  continue
              break
          except ValueError :
              print("\nInvalid input!")
      Notes.delete_note(node)

    elif choice == 5 :
      print("\nExited successfully!")
      break

  except ValueError:
    print("\nInvalid choice!")

