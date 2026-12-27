from prettytable import PrettyTable # Pretty table brukes til å vise jobbene dine i en ryddig tabell.
import sqlite3 # Sqlite3 brukes til å opprette og kommunisere med SQLite-databasen.
from pathlib import Path #Path brukes til å finne riktig filsti til databasen.

#Sikrer at programmet alltid bruker den samme databasefilen, uansett hvilken mappe du starter programmet fra.
DB_PATH = Path(__file__).resolve().parent / "savedjobs.db" 

#Oppretter en tabellen "jobs" med 5 kolonner.
jobs = PrettyTable(["Role", "Firm", "Date Applied", "Deadline", "Status"]) 

#Funksjonen datab
def createDatabase():
    conn = sqlite3.connect(DB_PATH) #Oppretter en forbindelse til databasen. Hvis databasen ikke finnes, opprettes den.
    cur = conn.cursor() #Lager en cursor som lar brukeren utføre SQL-kommandoer mot databasen.

    #Oppretter tabellen jobs, dersom den ikke allerede finnes.
    cur.execute("""
                CREATE TABLE IF NOT EXISTS jobs(
                    id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    role TEXT,
                    firm TEXT,
                    date_applied TEXT,
                    date_due TEXT,
                    status TEXT
                )
            """)
    conn.commit() #Lagrer endringene i databasen.
    conn.close() #Lukker forbindelsen til databasen

#Viser innholdet i databasen
def showTableContents():
    jobs.clear_rows() #Vi fjerner de gamle allerede eksisterende radene i tabellen, før den henter ut det som står i databasem for å unngå duplikater.

    conn = sqlite3.connect(DB_PATH) #Kobler til databasen.
    cur = conn.cursor() #Lar brukere utføre kommandoer

    cur.execute("SELECT role, firm, date_applied, date_due, status FROM jobs")  #Henter informasjon fra databasen.
    saved_jobs = cur.fetchall() #Henter alle radene som SQL-spørringen fant.

    conn.close() #Lukker forbindelsen

    #Bruker for-loop til å gå gjennom alle jobbene du hentet fra databasen.
    for job in saved_jobs:
        #For hver jobb legges det til en ny rad i PrettyTable.
        jobs.add_row(job)

    print(jobs) #Printer ut tabellen

#Legger til en ny jobb

def addTable():
    role = input("Enter role: ")
    firm = input("Enter firm: ")
    date = input("Enter date applied: ")
    deadline = input("Enter deadline: ")
    status = input("Enter status: ")

    #Kobler til databasen og oppretter en cursor
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Her brukes SQL-Kommandoen Insert for å legge til en ny rad i tabellen. 
    # VALUES forteller hvilke verdier som skal settes inn. 
    # Spørsmålstegnene (?) er plassholdere for verdiene brukeren har sendt inn etter SQL-stringen.
    # Hvorfor brukes "?". Det gjør at verdiene sendes separat fra SQL-kommandoen, noe som beskytter mot SQL injection og problemer med spesialtegn i brukerens input.
    cur.execute("""INSERT INTO jobs (role, firm, date_applied, date_due, status)VALUES (?, ?, ?, ?, ?)""", (role, firm, date, deadline, status))

    conn.commit()
    conn.close()

    print("Job successfully saved!")


