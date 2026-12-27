def main():

    while True:
        try:
            checkAnswer()
            break
        except ValueError as e:
            print("Accepts only: Good or Bad")
            print("Error details:", e)
            continue

def checkAnswer():
    res = input("Hello, how are you?: ").lower().capitalize()
    if res == "Good":
        print("Am glad")
    elif res == "Bad":
        print("Am sad")
    else:
        raise ValueError("Invalid Answer")

main()

