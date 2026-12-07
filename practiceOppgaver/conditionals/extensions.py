def main():
    file = input("What is the file name?: ").lower()
    print(file)
    checkFile(file)

def checkFile(n):

    if n.endswith(".jpeg") or n.endswith(".jpg"):
        print("image/jpeg")
    elif n.endswith(".gif"):
        print("image/jpeg")
    elif n.endswith(".png"):
        print("image/png")
    elif n.endswith(".pdf"):
        print("application/pdf")
    elif n.endswith(".txt"):
            print("text/plain")
    elif n.endswith(".zip"):
            print("application/zip")
    else:
         print("application/octet-stream")
  
main()
