from prettytable import PrettyTable
from table import showTableContents, addTable


def main():
    print("Here is your current job table")
    showTableContents()
    #print out table

    answer = checkAnswer()
    print(answer)

def checkAnswer():

    while True:
        answer = input("Do you want to add a new job to the table? Y or N: ")
        
        if answer == "Y":
            addTable()
            return showTableContents()
        elif answer == "N":
            return "Good luck with the job search :)"
        else:
            print("You can only type 'Y' or 'N'")


main()