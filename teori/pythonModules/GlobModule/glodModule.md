# Python's glob module

The glob module allows you to search for files and folders using patterns.
A search engine for your computer.

## Importing glob

import glob

## Finding files using glob.glob()

The most important function is glob.glob().

files = glob.glob("*.txt")
print(files)

**Possible Output:**  
['notes.txt', 'report.txt']

## Understanding wildcards

| Wildcard | Meaning | Example |
|---|---|---|
| `*` | Any number of characters | `*.txt` |
| `?` | Exactly one character | `file?.txt` |
| `[ ]` | One character from a set | `file[12].txt` |

## Recursive searching

What if you want to search inside subfolders too?

files = glob.glob("**/*.py", recursive=True)

## Searching for multiple file types

files = glob.glob("*.txt") + glob.glob("*.pdf")

## Complex pattern matching

glob.glob("data/202*/sales_*.csv")
