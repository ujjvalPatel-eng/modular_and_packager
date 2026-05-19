import os

# Folder where all files will be stored
FOLDER_PATH = "MyFiles"


# ---------------- CREATE A TEXT FILE ---------------- #

def create_file(filename):

    try:
        os.makedirs(FOLDER_PATH, exist_ok=True)

        file_path = os.path.join(FOLDER_PATH, filename)

        with open(file_path, "w") as file:
            pass

        print(f"{filename} created successfully at {file_path}")

    except Exception as error:
        print("Error creating file:", error)


# ---------------- WRITE TO A FILE ---------------- #

def write_file(filename, text):

    try:
        file_path = os.path.join(FOLDER_PATH, filename)
        if not os.path.exists(file_path):
            print("Error: File does not exist. Please create the file first.")
            return
        with open(file_path, "w") as file:
            file.write(text)

    except Exception as error:
        print("Error writing file:", error)


# ---------------- READ A FILE ---------------- #

def read_file(filename):

    try:
        file_path = os.path.join(FOLDER_PATH, filename)
        if not os.path.exists(file_path):
            print("Error: File does not exist. Please create the file first.")
            return

        with open(file_path, "r") as file:
            content = file.read()

        return content

    except Exception as error:
        print("Error reading file:", error)


# ---------------- APPEND TO A FILE ---------------- #

def append_file(filename, text):

    try:
        file_path = os.path.join(FOLDER_PATH, filename)

        if not os.path.exists(file_path):
            print("Error: File does not exist. Please create the file first.")
            return

        with open(file_path, "a") as file:
            file.write(text)

        print("Data appended successfully.")

    except Exception as error:
        print("Error appending file:", error)