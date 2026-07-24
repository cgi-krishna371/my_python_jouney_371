# -----------------------------
# Function outside the class
# -----------------------------
def welcome_message():
    print("Welcome to Day 3: Functions and Methods")
    print("----------------------------------------")


# -----------------------------
# Class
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

    def change_folder(self, folder_path_switch):
        self.folder_path = folder_path_switch
        print("Folder path has been switched to:", self.folder_path)

    def get_folder(self):
        return self.folder_path

    def call_me_externally(self):
        print("I am being called by another method")

    def call_another_method(self):
        self.call_me_externally()
        print("We called the another method successfully")


# -----------------------------
# Function outside the class
# -----------------------------
def bye_message_function():
    print("Happy Learning - End of Day 3")
    print("----------------------------------------")