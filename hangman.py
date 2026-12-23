#word = "Rashgoat"
#wordLength = len(word)
#for index in range (0,wordLength):
#    print("Index",index,"Letter",word[index])

def main():
    letter = "s"
    word = "television"
    location= findLetterIn(letter,word)
    print ("Found",letter,"at position",location)

def findLetterIn(letter,word):

    print("I am looking for ",letter,"in",word)
    wordLength = len(word)
    for index in range (0,wordLength):
        if letter == word[index]:
            print("Found at pos:",index)
            location=index
    return location
main()
