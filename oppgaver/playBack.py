def main():
    x = input("Skriv in noen ord og se hva som skjer med mellomrommene: ")
    mellomRom(x)


def mellomRom(n):

    ny = n.replace(" ", "...")
    print(ny)

main()
