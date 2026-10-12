
#tell the user to insert a coin, one by one
#after each insert, inform the user of how much is due 
#once the user has inserted the minimum of 50 cents 
#give back the change to the user

##only integers, and accept on these integers (5 cents, 10 scents, 25 cents)


def main():
    
    coin = int(input("Insert coin: "))
    checkCoin()

def checkCoin(coin):

    insertedPrice = 0
    cokePrice = coin + insertedPrice

    while cokePrice < 50:
        if (coin != 5 and coin != 10 and coin != 25):
            print(coin)
            print("Invalid coin. We only accept: (5 cents, 10 scents, 25 cents)")
        elif :
            totalPrice = cokePrice + coin
            print("Amount due: ", )
            print("Total pris: ", totalPrice)
        else:
            print("Change Owned: ")
        continue
main()
