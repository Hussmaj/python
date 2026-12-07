def main():
    camelCase = input("Camelcase: ")
    snakeCase = checkCamel(camelCase)

    print("snake_case:", snakeCase)

def checkCamel(n):
  
    #Lager en tom streng som heter snakeCase, gjennom loopen legger jeg til og sjekker 1 og 1 bokstav.
    redigertCamelCase = ""
    for bokstav in n:
            if bokstav.isupper():
                redigertCamelCase = redigertCamelCase + "_" + bokstav.lower()
            else:
               redigertCamelCase = redigertCamelCase + bokstav               
    return redigertCamelCase

main()
