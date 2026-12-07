#Promt the user to input a fruit
#All fruits should be case-insensitively, converted to upper or lower case, all not fruits should be ignored. 
#Then outouts the number of calories in one portion of the fruit
#Use dictioneries instead of 20 boolean equations.

def main():

    fruit = input("Type in a fruit: ")
    checkFruit(fruit)


def checkFruit(n):

    fruits = [
        {"fruit": "Apple", "calories": "130"},
        {"fruit": "Avocado", "calories": "50"},
        {"fruit": "Banana", "calories": "110"},
        {"fruit": "Cantaloupe", "calories": "50"},
        {"fruit": "Grapefruit", "calories": "60"},
        {"fruit": "Grapes", "calories": "90"},
        {"fruit": "Honeydew Melon", "calories": "50"},
        {"fruit": "Kiwifruit", "calories": "90"},
        {"fruit": "Lemon", "calories": "15"},
        {"fruit": "Lime", "calories": "20"},
        {"fruit": "Nectarine", "calories": "60"},
        {"fruit": "Orange", "calories": "80"},
        {"fruit": "Peach", "calories": "60"},
        {"fruit": "Pear", "calories": "100"},
        {"fruit": "Pineapple", "calories": "50"},
        {"fruit": "Plums", "calories": "70"},
        {"fruit": "Strawberries", "calories": "50"},
        {"fruit": "Tangerine", "calories": "50"},
        {"fruit": "Watermelon", "calories": "80"},
    ]

    for item in fruits:
        if item["fruit"] == n:
            print("Calories: ", item["calories"])
            break
       
main()
