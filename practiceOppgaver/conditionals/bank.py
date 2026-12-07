def main():
    greet = input("Greeting:" )
    checkHello(greet.lower())

def checkHello(n):
    if n == "hello":
        print("$0")
    elif n.startswith("h"):
        print("$20")
    else:
        print("$100")

main()
