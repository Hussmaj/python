from prettytable import PrettyTable
from table import showTableContents, addTable, createDatabase


def main():
    createDatabase()
    print("Here is your current job table")
    showTableContents()

    checkAnswer()
    #print(answer)

def checkAnswer():

    while True:
        answer = input("Do you want to add a new job to the table? Y or N: ")
        
        if answer == "Y":
            addTable()
            showTableContents()
            return
        elif answer == "N":
            return "Good luck with the job search :)"
        else:
            print("You can only type 'Y' or 'N'")

if __name__ == "__main__":
    main()
