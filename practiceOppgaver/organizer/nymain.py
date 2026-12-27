import os
import shutil
from datetime import datetime
from pathlib import Path

def main():

    mappe = Path(r"C:\Users\Husig\Testing4")
    print("Hello! Welcome to my upgraded file organizer")

    createYearFolders(mappe)
    print("Everything is sorted :)")
    #sortFolder()

def createYearFolders(mappe):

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
            
            if not os.path.exists(maalSti):
            #Flytter filen til riktig årsmapppe
                shutil.move(filSti, yearMappe)
                createMonthFolder(yearMappe)
            else:
                binMappe = os.path.join(mappe, "Duplicates")
                os.makedirs(binMappe, exist_ok=True)
                shutil.move(filSti, binMappe)
                print(i, "Flyttet til søppel, fordi den allerede eksisterer")

def createMonthFolder(n):
    #Går gjennom mappen
    for i in os.listdir(n):
            filSti = os.path.join(n, i)
            if os.path.isfile(filSti):
                timestamp = os.path.getmtime(filSti)

                month = datetime.fromtimestamp(timestamp)
                monthletter = month.strftime("%m-%b") 
                #print(monthletter)
                monthMappe = os.path.join(n, str(monthletter))
      
                #Oppretter månedsmappen hvis ikke eksisterer
                os.makedirs(monthMappe, exist_ok=True)
                maalSti = os.path.join(monthMappe, i)
                if not os.path.exists(maalSti):
                #Flytter filen til riktig årsmapppe
                    shutil.move(filSti, monthMappe)
                else:
                    binMappe = os.path.join(n, "Duplicates")
                    os.makedirs(binMappe, exist_ok=True)
                    shutil.move(filSti, binMappe)
                    print(i, "Flyttet til søppel, fordi den allerede eksisterer")
    

main()
