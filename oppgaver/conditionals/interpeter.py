def main():
    calculate = input("You can eiher add, substract, divide and multipy to numbers, not more. \nExpression:")
    x, y, z = calculate.split(" ")
    split(x, y, z)

def split(a, b, c):
#A = first number | B = operator(+,-,/,*) | C = second number
    if b == "+":
        res = int(a) + int(c)
        nyRes = format(res, '.1f')
        print(nyRes)
    elif b == "-":
        res = int(a) - int(c)
        nyRes = format(res, '.1f')
        print(nyRes)
    elif b == "/":
        res = int(a) / int(c)
        nyRes = format(res, '.1f')
        print(nyRes)
    elif b == "*":
            res = int(a) * int(c)
            nyRes = format(res, '.1f')
            print(nyRes)
    else:
         print("Operator not available")
main()
