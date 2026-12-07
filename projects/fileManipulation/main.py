## Pyhton script for printing out the names in order extracted form the username.csv file
import subprocess

names = subprocess.run("./extract.sh", capture_output=True, text=True)

for i in names.stdout.splitlines():
        if i.strip():
                print("Names: ", i)
