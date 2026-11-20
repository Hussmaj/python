from prettytable import PrettyTable
from table import showTableContents, addTable, createDatabase


def main():
    createDatabase() #Calling the createDatabase function
    print("Here is your current job table")
    showTableContents() #Calling the showTableContents function

    checkAnswer() #Calling the checkAnswer function


#Sjekker om brukeren skal legge til en stilling eller ikke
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


# Denne koden kontrollere når hovedfunksjonen(main) skal kjøres.
# __name__ er en innebygd python variabel, og den forteller Python hvordan filen blir brukt
# Hvorfor er dette viktig? Fordi jeg importerer funksjoner fra table.py i main.py. 
# if __name__ == "__main__" sørger for at hovedprogrammet bare starter når jeg kjører main.py direkte. 
# Hvis jeg importerer main.py fra en annen fil, kan jeg bruke funksjonene uten at hele programmet starter automatisk. 
# Den hindrer at programmet starter automatisk når jeg bare importerer filen for å bruke funksjonene.
if __name__ == "__main__": 
    main()
