
#tell the user to insert a coin, one by one
#after each insert, inform the user of how much is due 
#once the user has inserted the minimum of 50 cents 
#give back the change to the user

##only integers, and accept on these integers (5 cents, 10 scents, 25 cents)

def main():

    cokePrice = 50
    paidIN = 0

    while paidIN < cokePrice:
        leftAmount = cokePrice - paidIN
        print("Amount due: ", leftAmount)
        coin = int(input("Insert coin: "))

        if(coin == 5 or coin == 10 or coin == 25):
           paidIN = paidIN + coin
        else:
            print("Invalid coin. We only accept: (5 cents, 10 scents, 25 cents)")
     
        change = paidIN - cokePrice
        print("Change:", change)
    

main()
