from pathlib import Path
import os
import shutil
def create_folder():
    try:
        name = input("Enter name: ").strip()
        p = Path(name)
        p.mkdir(exist_ok=True)
        print("\n")
        print("Folder created")
        print("\n")
    except Exception as err:
        print(f"ERROR: {err}")
        print("\n")

def print_files_folder():
    try:
        p = Path("")
        items = list(p.rglob("*"))
        for i, v in enumerate(items):
            print(f"{i+1}: {v}")
            print("\n")
        return items
    except Exception as err:
        print(f"ERROR: {err}")
        print("\n")

def delete_folder():
    try:
        items = print_files_folder()
        name = input("Enter folder name which you want to delete: ").strip()
        p = Path(name)
        if p not in items:
            print("Folder not Exist!")
        else:
            confirm = input(f"Confrim you want to delete {name} folder(yes or no?): ").strip()
            if confirm == 'yes':
                shutil.rmtree(p)
                print("\n")
                print("Folder and its content was deleted")
                print("\n")
    except Exception as err:
        print(f"ERROR: {err}")
        print("\n")

def update_folder():
    try: 
        items = print_files_folder()
        name = input("Enter folder name: ").strip()
        p = Path(name)
        if p not in items:
            print("Folder not Exist!")
        elif p.is_dir():
            new_name = input("Enter new name: ")
            new_p = Path(new_name)
            p.rename(new_p)
            print("\n")
            print("Folder updated!")
            print("\n")
    except Exception as err:
        print(f"ERROR: {err}")
        print("\n")

def create_file():
    try:
        file_name = input("Enter File name: ")
        p = Path(file_name)
        if p.exists() and p.is_file():
            print("File already Exist")
            print("\n")
        else:
            open(file_name, 'x')
            print("\n")
    except Exception as err:
       print(f"ERROR: {err}")
       print("\n")


def read_file():
    try:
        items = print_files_folder()
        file_name = input("Enter file name: ").strip()
        p = Path(file_name)
        if p in items and p.is_file():
            with open(p) as fs:
                print(fs.read())
                print("\n")
                print("File logged Successfully!")
                print("\n")
        else:
            print("File not exist!")
            print("\n")
    except Exception as err:
        print(f"ERROR: {err}")
        print("\n")

def update_file():
    try:
        items = print_files_folder()
        file_name = input("Enter file name: ").strip()
        p = Path(file_name)
        if p in items and p.is_file():
            mode = input("Do you want Rename, append or Overwirte(r or a or w?): ").strip()
            if mode == 'r':
                new_name = input("Enter your new name: ")
                new_p = Path(new_name)
                p.rename(new_p)
                print("\n")
                print("file renamed!")
                print("\n")
            elif mode == 'a':
                data = input("Enter data which you want to add: ").strip()
                with open(p, mode) as fs:
                    fs.write(data)
                    print('\n')
                    print("Append successfully")
                    print("\n")
            elif mode == 'w':
                data = input("Enter data which you want to add: ")
                with open(p, mode) as fs:
                    fs.write(data)
                    print("\n")
                    print("Overwrite Successfully")
                    print("\n")
            else:
                print("Warning: Enter anonymous aplabet")
                print("\n")
        else:
            print("file not Exist!")
            print("\n")
    except Exception as err:
        print(f"ERROR: {err}")
        print("\n")

def delete_file():
    try:
        items = print_files_folder()
        file_name = input("Enter file name: ")
        p = Path(file_name)
        if p in items and p.is_file():
            os.remove(p)
            print("\n")
            print("Delete successfully!")
            print("\n")
        else:
            print("file not exist!")
            print("\n")
    except Exception as err:
        print(f"ERROR: {err}")
        print("\n")


while True:
    print("\n")
    print("Which Task which you want to perform: ")
    print("Enter 1 for Create Folder")
    print("Enter 2 for Read the Folder/files")
    print("Enter 3 for Update Folder")
    print("Enter 4 for Delete Folder")
    print("Enter 5 for Create file")
    print("Enter 6 for Read file")
    print("Enter 7 for Update file")
    print("Enter 8 for Delete file")
    print("Enter 0 for exit the program")
    task_number = int(input("Enter number:- "))


    if task_number == 1:
        create_folder()

    elif task_number == 2:
        print_files_folder()

    elif task_number == 3:
        update_folder()

    elif task_number == 4:
        delete_folder()

    elif task_number == 5:
        create_file()

    elif task_number == 6:
        read_file()

    elif task_number == 7:
        update_file()

    elif task_number == 8:
        delete_file()
    
    elif task_number == 0:
        print('\n')
        print("Exited!")
        break
    else:
        print("\n")
        print("Unwanted number enter!")