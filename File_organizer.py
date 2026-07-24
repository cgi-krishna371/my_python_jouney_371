# -----------------------------
# Function (Outside the Class)
# -----------------------------
def welcome_message():
    print("Welcome to the File Organizer Program!")
    print("--------------------------------------")


# -----------------------------
# Class Definition
# -----------------------------
class FileOrganizer:

    def __init__(self, folder_path):
        self.folder_path = folder_path

    def display_folder(self):
        print("==================")
        print("Folder Name")
        print("==================")
        print(self.folder_path)
        print("self =", self)
        print("========= END =========")


# -----------------------------
# Create Objects
# -----------------------------
organizer1 = FileOrganizer("Downloads")
organizer2 = FileOrganizer("Desktop")
organizer3 = FileOrganizer("Pictures")


# -----------------------------
# Calling a Function
# -----------------------------
welcome_message()


# -----------------------------
# Printing Object References
# -----------------------------
print(organizer1)
print(organizer2)
print(organizer3)


# -----------------------------
# Calling Methods
# -----------------------------
organizer1.display_folder()
organizer2.display_folder()
organizer3.display_folder()