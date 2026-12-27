import subprocess


names = subprocess.run("./extract.sh", capture_output=True, text=True)

for i in names:
    print("Names: ", names.stdout, sep=" ")

