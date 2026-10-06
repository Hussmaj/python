def main():
    
    emoji = input("Type Hello :) or Hello :( and see the different results: \n")Hee
    emoji = convert(emoji)
    print(emoji)

def convert(n):

    x = n.replace(":)", "🙂")
    x = x.replace(":(", "🙁")
  
    return x


main()
