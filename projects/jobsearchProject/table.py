from prettytable import PrettyTable

table = PrettyTable(["Role", "Firm", "Date Applied", "Deadline", "Status"])

table.add_row(["Systemingeniør", "Hei AS", "07/11/26", "22/11/26", "Sent"])
table.add_row(["Systemadmininstartor", "Logitech AS", "05/11/26", "25/11/26", "Sent"])
table.add_row(["Systemdeveloper", "Microsoft", "15/11/26", "25/11/26", "Rejected"])

def showTableContents():
    print(table)


def addTable():
    role = input("Enter role: ")
    firm = input("Enter firm: ")
    date = input("Enter date applied: ")
    deadline = input("Enter deadline: ")
    status = input("Enter status: ")

    table.add_row([role, firm, date, deadline, status])
