# 📂 File & Folder Manager (Python CLI Tool)

A simple and interactive **File & Folder Management System** built using Python.  
This CLI tool allows users to **Create, Read, Update, and Delete (CRUD)** both files and folders using menu-driven inputs.

Perfect for beginners learning:
- Python file handling  
- Pathlib  
- Exception handling  
- Basic CLI applications  

---

## 🚀 Features

### 📁 Folder Operations
- Create folder  
- List all folders & files  
- Rename folder  
- Delete folder (with all its contents)

### 📄 File Operations
- Create a new file  
- Read file content  
- Rename file  
- Append content  
- Overwrite content  
- Delete file  

---

## 🛠️ Technologies Used
- **Python 3**
- `pathlib` for modern path handling  
- `os` & `shutil` for file system operations  

---

## 📦 Installation

Clone this repository:

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>


📜 How to Use

When you run the program, you’ll see a menu:

Which Task you want to perform:
1 → Create Folder
2 → Read Folder/Files
3 → Update Folder
4 → Delete Folder
5 → Create File
6 → Read File
7 → Update File
8 → Delete File
0 → Exit

Just enter the number for the operation you want to perform.

⚠️ Limitations

 - Deleting a folder removes all content inside it.
 - Listing all files may also show system/hidden files depending on directory.
 - No validation for invalid path characters.
 - Menu crashes if user enters a non-number (can be improved).


📚 Future Improvements

 - Add color output using colorama
 - Add better UI/menus
 - Add path selection instead of default current directory
 - Convert into a GUI version using Tkinter or PyQt


 🤝 Contributing

Feel free to fork this repo and submit pull requests!