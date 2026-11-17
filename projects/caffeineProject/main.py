def main():
    
    cups = checkNum()

    print(f"You have drank {cups} cups of coffee today and have gotten {checkCaffeine(cups)} mg of caffeine")

    if checkCaffeine(cups) > 400:
        print("You have exceeded the recommened amount of caffeine for today! :(")
    else:
        print("You are under the recommened amount of caffeine for today! Great job! :)")
   
#Calculates the amount of caffeine
def checkCaffeine(n):

    #Avg caffien per cup 200ml of coffee
    caffeine = 85
    total = int(caffeine * n)
    return total

#Checks the user input for mistakes
def checkNum():
    while True:
        user_input = input("How many cups of coffee did you drink today?: ")
        try:
            cups = int(user_input)
        except ValueError:
            print(f"{user_input} is not an integer")
        else:
            return cups

main()

##Feilsøking

'''
Jeg fikk opp en feil "UnboundLocalError cannot access local variable 'cups'"
Grunnet fordi variabelen caps kunne få en verdi kun når den fikk en integer og aldri en string. 

Før:

- I denne her tar den kun imot integer, så hvis jeg skriver "hei" så vil python ikke greie å lage eller assigne en verdi til variablen cups. 

def checkNum():
    while True:
        try:
            cups = int(input("How many cups of coffee did you drink today?: "))
        except ValueError:
            print(cups + " is not an integer")
        else:
            return cups

Etter:

- Denne tar imot user input som en streng og converter den til en Int når den skal sjekke hva det er.

def checkNum():
    while True:
        user_input = input("How many cups of coffee did you drink today?: ")
        try:
            cups = int(user_input)
        except ValueError:
            print(f"{user_input} is not an integer")
        else:
            return cups


'''

