# The shutil Module

The shutil module is another Python module used to manage files and folders.

The os module helps you interact with the file system, while the shutil module makes it easier to perform larger file-management operations, such as copying, moving and deleting entire folders.

**If you want to:**

- Make a copy of all 50 files.  
- Move the entire folder somewhere else.  
- Delete the folder and everything inside it.  

Instead of handling each file individually, shutil can do these operations for you.

### Importing the shutil module

import shutil


## Copying files using shutil.copy()

**Creating a copy or backup file:**    
shutil.copy("notes.txt", "notes_backup.txt")

Important: shutil.copy() copies the file contents and permission bits, but not all metadata.

## Copying entire folders using shutil.copytree()

You want to duplicate a entire folder, including everything inside it.  
Instead of copying each file individually, use: 

shutil.copytree("MyProject", "MyProject_Backup")

**Possible output:**

MyProject/
    main.py
    notes.txt
    images/
        photo.jpg 

MyProject_Backup/
    main.py
    notes.txt
    images/
        photo.jpg

## Moving files and folders using shutil.move()

shutil.move("Documents/notes.txt", "Backups/")

The important difference is that the file is relocated, not duplicated.

## Deleting entire folders using shutil.rmtree()

shutil.rmtree("OldProject")

**Important:**
shutil.rmtree() is dangerous if used incorrectly. It deletes the directory and its contents permanently in the normal case. Make sure you specify the correct folder before executing it.

