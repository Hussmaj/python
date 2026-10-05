def main():
    emoji = input("Type :) or  :( to see the emjoi of it:")
    emoji = convert(emoji)
    print(emoji)
    
def convert(n):

    x = n.replace(":)", "🙂")
    x = x.replace(":(", "🙁")
  
    return x

main()
