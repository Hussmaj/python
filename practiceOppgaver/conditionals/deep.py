def main():
    answer = input("What is the Answer to the greatest Question of Life, the Universe, and everything? ")
    answerCheck(answer.lower()) #Gjør om alt input til lowercase

def answerCheck(n):
    if n == "42" or n == "forty-two" or n == "forty two":
        print("Yes")
    else:
        print("NO")

main()
