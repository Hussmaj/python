#User will input a text
#Print out the same message but without the wovels. (A, E, I, O, U)
#Wether the text is inputted as upper or lowercase

def main():
    str = input("Input: ")
    for s in str:
        if not is_vocal(s):
            print(s, end="")
        print
        

def is_vocal(n):

    vokaler = ['a', 'e', 'i', 'o', 'u']
    return n.lower() in vokaler

main()
