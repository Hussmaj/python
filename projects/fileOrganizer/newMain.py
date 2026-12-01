import os
import shutil
from datetime import datetime
from pathlib import Path

def main():

    mappe = Path(r"C:\Users\Husig\Testing2")
    print("Hello! Welcome to my upgraded file organizer")

    createFolders(mappe)
    #sortFolder()

def createFolders(mappe):

    #Går gjennom mappen
    for i in os.listdir(mappe):
        #Setter sammen mappe stien og filnavnet for å lage en ny fullstendig fil.
        filSti = os.path.join(mappe, i)

        #Sjekker om det er en fil
        if os.path.isfile(filSti):
            #getmtime() henter ut siste modifiserings tid.
            timestamp = os.path.getmtime(filSti)
            #Henter ut årstallet
            year = datetime.fromtimestamp(timestamp).year
            # Lager filstien til årsmappen ved å kombinere hovedmappen med årstallet
            yearMappe = os.path.join(mappe, str(year))
            #Oppretter årsmappen hvis den allerede ikke eksisterer
            os.makedirs(yearMappe, exist_ok=True)
            maalSti = os.path.join(yearMappe, i)
            #print("Her blir svaret: ", maalSti)
            if not os.path.exists(maalSti):
            #Flytter filen til riktig årsmapppe
                shutil.move(filSti, yearMappe)
            # Dukker det opp duplikater så plasseres disse i en egen mappe for å ikke overskrive
            else:
                binMappe = os.path.join(mappe, "Duplicates")
                os.makedirs(binMappe, exist_ok=True)
                shutil.move(filSti, binMappe)
                print(i, "Flyttet til søppel, fordi den allerede eksisterer")

#def sortFolder():

#Denne funksjonen skal sortere ytteligere inne i filene til å plassere de i måned mapper, for bedre sortering.

main()
