import os
import shutil
import re
from pathlib import Path

def main():
        
    print("Hello! Welcome to my file organizer")

    #Kaller på funksjoner
    #countFolderContents()
    sortFiles()

'''
def countFolderContents():

    count = sum(1 for name in os.listdir(mappe)if os.path.isfile(os.path.join(mappe, name)))
    folders = sum(1 for foldername in os.listdir(mappe)if os.path.isdir(os.path.join(mappe, foldername)))

    print("You have a total of", count, "Files")
    print("You have a total of", folders, "Folders")
'''

def sortFiles():
    #Lager filene hvis de ikke allerede eksisterer
    #Finner filene som har ordet CV og flytter dem in i CV mappen
    #Finner filene som har ender med (.jpeg, .jpg, png) og flytter dem in i Image mappen

    #Bytter til riktig fil sti
    os.chdir(mappe)

    #Lager mappe navn
    folderCV = Path("CV")
    folderImage = Path("Images")
    folderPDF = Path("PDF_Documents")
    folderKomprimert = Path("Zip_Mapper")

    #Tester å opprette mappene før for-loopen (gjør ingenting hvis den finnes fra før)
    try:
        #Sjekker hvis mappene allerede eksisterer
        folderCV.mkdir(exist_ok=True) or folderImage.mkdir(exist_ok=True) or folderPDF.mkdir(exist_ok=True) or folderKomprimert.mkdir(exist_ok=True) 
        print("CV, Image and PDF folder are created")
    except FileExistsError:
        print("CV, Image and PDF folder allready exists")

    #Går gjennom mappen med listdir() som sjekker alle filer og mapper 
    for i in os.listdir():
        #Sjekker hvis i er en fil, har ordet "CV" i navnet, ignorerer store bokstaver leser "cv og CV" som samme ord, og ender med .pdf.
        if os.path.isfile(i) and re.search(r"CV", i, re.IGNORECASE) and i.endswith(".pdf"):
            #Sjekker hvis filen ikke eksisterer allerede i mappen og flytter den inn i mappen
            if not os.path.exists(os.path.join(folderCV, i)):
                #Flytter filen i inn i mappen folderCV
                shutil.move(i, folderCV)
                print("Flyttet CV. Funker ok")
            #Hvis den eksisterer, så flytter den ingen ting.
            else:
                print("File allready exists in the directory")
        #Sjekker hvis den inneholder ikke ordet CV og ender med .pdf
        elif not re.search(r"CV", i) and i.endswith(".pdf"):
            if not os.path.exists(os.path.join(folderPDF, i)):
                shutil.move(i, folderPDF)
            else:
                print("File allready exists in the directory")
        #Sjekker om det er en zip mappe
        elif (i.lower().endswith(".zip") or i.endswith(".dem") or i.endswith(".zst")):
            if not os.path.exists(os.path.join(folderKomprimert, i)):
                shutil.move(i, folderKomprimert)
            else:
                print("File allready exists in the directory")
              
        #Sjekker hvis en fil ender med (.jpeg, .jpg, png) og flytter dem in i Image mappen og hvis det er en fil
        elif (i.lower().endswith(".jpeg") or i.endswith(".jpg") or i.endswith(".png") and os.path.isfile(i)):
            #Sjekker hvis filen ikke eksisterer allerede i mappen og flytter den inn i mappen
            if not os.path.exists(os.path.join(folderImage, i)):
                #Flytter filen i inn i mappen folderImage
                shutil.move(i, folderImage)
                print("Flyttet bilder. Funker ok")
            #Hvis den eksisterer, så flytter den ingen ting.
            else:
                print("File allready exists in the directory")

mappe = Path(r"C:\Users\Husig\Testing")

main()
