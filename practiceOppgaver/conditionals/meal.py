# Ask user what is the time
# outputs whether its breakfeast time(07:00-08:00), lunch time(12:00-13:00), dinner time(18:00-19:00).   
# if the users inserts a time out of these scopes, print out no meal time now.
# We assume that the user will type in the time in a 24h-format. example: 07:00, 19:31, 13:40.


def main():
    time = input("Check what meal time its is: ")
    hours, minutes = time.split(":", 1)

    floatHours = float(hours)
    floatMinutes = float(minutes)

    result = floatHours + (floatMinutes / 60)
    print(result)
    
    convert(result)

#This function will tell what time it is. 
def convert(n):
    if 7 <= n <= 8:
        print("Breakfast")
    elif 12 <= n <= 13:
        print("Lunsh")
    elif 18 <= n <= 19:
            print("Dinner")
    else:
        print("No meals at this mome")


# If funksjonen sørger for at main() bare kjøres automatisk når filen kjøres direkte.
# Dette brukes hvis jeg skal bruke denne fila i en annet program/fil. 
if __name__ == "__main__":
    main()


