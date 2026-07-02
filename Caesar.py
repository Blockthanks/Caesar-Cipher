import time

Alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
InputKey = int()
InputText = str()



def StartFunc():
    print("--------------------------------------------------")
    print("Main Menu")
    print()
    print("Press 1 to crypt or encrypt text. Press 0 to quit.")
    print("--------------------------------------------------")
    InputKey = input()
        
    if InputKey == "1":
        CryptFunc()
    elif InputKey == "0":
        quit()
    else:
        print("Invalid key.")
        StartFunc()



def CryptFunc():

    Result = str()

    print("Please type the text in.")
    InputText = str(input()).upper()

    print("Please type the number you want to crypt or encrypt.")
    InputKey = int(input())

    # ok welcher praktikant nimmt als wert null?
    if InputKey == 0:
        print("You cannot crypt with the value '0'. Please try again.")
        time.sleep(2)
        CryptFunc()

    for Letter in InputText:
        if Letter in Alphabet:
            Pos = Alphabet.index(Letter) + InputKey
            Pos = Pos % 26
            Result = Result + Alphabet[Pos]
        else:
            Result += Letter

    print("Crypted text: " + Result)
    print("Key: " + str(InputKey))

    print("Press any key to continue . . .")
    input()

    print(); print(); print();

    StartFunc()



StartFunc()
