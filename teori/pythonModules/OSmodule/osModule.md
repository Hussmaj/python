# The OS module

The os module allows Python to communicate with your computer's operating system and perform tasks involving files, folders, and directories.

The os module lets Python interact with your computer's file system. It helps you create, delete, rename, move, inspect and navigate files and folders. Once you understand these functions, automating file management becomes much easier.

## If you want to:

* Create a folder.  
* Delete a file.  
* Rename a document.  
* Find out where a file is stored.  
* Check how large a file is.  
* Move between folders.

Instead of doing these things manually, you can write Python code to do them for you.
### Importting the OS module  
Import the OS module: import os

### Creating a file or folder:
os.mkdir("newFolder") — Create a folder

os.mknod("notes.txt") - Creates a file

### Deleting a file or folder:

os.rmdir() - Delete an empty folder. Important: The folder must be empty.

os.remove() - Deletes a file. 

### Renaming and moving files:

os.rename("old_name.txt", "new_name.txt") - Renaming file

os.rename("notes.txt", "MyFolder/notes.txt") - Moving file to another folder

### Navigating get current dir or change current dir:

os.getcwd() — Get current working directory

os.chdir() — Change current working directory

os.listdir() — List files and folders

### Getting information about files using:

Sometimes you don't just want to find a file. You want to know more about it.

**Code example:**  
info = os.stat("notes.txt")

print(info)

**Attribtes:**
st_size — File size
st_mtime - Last modification time
st_mode — File permissions and type

**Code example:**  
**Example 1:**  
info = os.stat("notes.txt")  
print(info.st_size)
Result might be: 2048 bytes

**Example 2:**  
info = os.stat("notes.txt")  
print(info.st_mtime)
Result: 1764500000.0 
This number represents the time when the file was last modified.

It represents the number of seconds since January 1, 1970, which is known as the Unix epoch.

To convert it into a readable date, code example:   
info = os.stat("notes.txt")

date = datetime.fromtimestamp(info.st_mtime)

print(date)
You get something like: 2026-11-30 10:30:00

**Example 3:**  
info = os.stat("notes.txt")  
print(stat.filemode(info.st_mode))  

Possible output: -rw-r--r--

### Path manipulation using os.path

**Example 1: os.path.join() — Combine paths**   
path = os.path.join("Documents", "notes.txt")

print(path)

Possible output: Documents/notes.txt

**Example 2: os.path.basename() — Get the filename**  
path = "/home/user/Documents/notes.txt"

print(os.path.basename(path))

Possible output: notes.txt

**Example 3: os.path.exists() — Check whether a path exists**
print(os.path.exists("notes.txt"))  

Possible output: True


