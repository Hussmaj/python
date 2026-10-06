def main():
    mass = int(input("Type in a mass measured in KG and i wll calculate how many joules this mass is: \nM: "))
    enstein(mass)

def enstein(n):
    c = 300000000 ** 2
    E = n * c
    print("E:", E)

main()
