# @Blockthanks
#
# This python script is doing some crazy stuff with caesar cipher.


# Import libaries.
import time
import configparser
import tkinter
from tkinter import filedialog

# Create variables.
Alphabet = str("""ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789äöüÄÖÜßáàâãåæçéèêëíìîïñóòôõøœúùûýÿÁÀÂÃÅÆÇÉÈÊËÍÌÎÏÑÓÒÔÕØŒÚÙÛÝ!\"#$%&'()*+,-./:;<=>?@[]^_`{|}~€£₽₺¥₹฿""")
AlphabetLegacy = str("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
AlphabetLength = len(Alphabet)
AlphabetLegacyLength = len(AlphabetLegacy)
InputKey = int()
InputText = str("")

# Create config variables.
Config = configparser.ConfigParser()
ConfigFile = "CaesarConfig.ini"



# Function for the start menu.
def StartFunc():

    # Refresh the values.
    RefreshValuesFunc()

    # Print the main menu.
    print("-----------------------------------------------------------------------------")
    print("                         Project: Caesar - Main Menu                         ")
    print(                                                                               )
    print("Press 1 to encrypt/decrypt text. Press 2 to enter settings. Press 0 to quit. ")
    print("-----------------------------------------------------------------------------")

    # Wait for the user to get input.
    InputKey = input()
    
    # Check what number got pressed.
    if InputKey == "1":
        if LegacyMode == False:
            CryptFunc(InputText)
        else:
            LegacyCryptFunc(InputText)
    elif InputKey == "2":
        SettingsFunc()
    elif InputKey == "0":
        quit()
    else:
        print("Invalid key detected.")
        StartFunc()



# Function for the settings menu.
def SettingsFunc():

    # Refresh the values.
    RefreshValuesFunc()

    # Print the settings menu.
    print("-----------------------------------------------------------------------------")
    print("Settings                                                                     ")
    print(                                                                               )
    print("Disable or enable modes by pressing the linked number, it will then switch   ")
    print("their values immediately.                                                    ")
    print(                                                                               )
    print("Press 0 to quit settings.                                                    ")
    print(                                                                               )
    print("1: LegacyMode: " + str(LegacyMode)                                            )
    print("2: TxTMode: " + str(TxTMode)                                                  )
    print("-----------------------------------------------------------------------------")

    # Wait for the user to get input.
    InputKey = input()

    # Check what number got pressed.
    if InputKey == "0":
        StartFunc()
    elif InputKey == "1":
        if LegacyMode == True:
            LegacyMode == False
            Config.set("Settings", "LegacyMode", "False")
        else:
            LegacyMode == True
            Config.set("Settings", "LegacyMode", "True")
    elif InputKey == "2":
        if TxTMode == True:
            TxTMode == False
            Config.set("Settings", "TxTMode", "False")
        else:
            TxTMode == True
            Config.set("Settings", "TxTMode", "True")
    else:
        print("Invalid key detected.")
    
    # Overwrite the file.
    with open(ConfigFile, "w") as File:
        Config.write(File)

    # Trigger functions.
    RefreshValuesFunc()
    SettingsFunc()



# Function to crypt text.
def CryptFunc(InputText):

    # Refresh the values.
    RefreshValuesFunc()

    # Create a new variable.
    Result = str()

    # Check if the InputText has any text.
    if InputText == str(""):
        # If enabled, trigger the function. And if disabled, wait for the user to get input.
        if TxTMode == True:
            TxtModeFunc()
        else:
            print("Please type the text in.")
            InputText = str(input())

    # Use while to check if the user pressed invalid keys or not.
    while True:
        # Wait for the user to get input.
        print("Please type the number you want to encrypt or decrypt.")
        InputKey = input()

        # Check if the user pressed invalid keys, if not, convert the variable to int.
        if not InputKey or InputKey == "0":
            print("Invalid key detected.")
        else:
            InputKey = int(InputKey)
            break

    # Do some fancy encryption or decryption
    for Letter in InputText:
        if Letter in Alphabet:
            Pos = Alphabet.index(Letter) + InputKey
            Pos = Pos % AlphabetLength
            Result = Result + Alphabet[Pos]
        else:
            Result += Letter

    # Print some stuff
    print("Crypted text: ")
    print()
    print(Result)
    print()
    print("Key: " + str(InputKey))

    # Print to wait for the user.
    print("Press any key to continue . . .")
    input()

    # Print three times again.
    print(); print(); print();

    # Trigger the menu function to go back.
    StartFunc()



# Legacy function that uses the normal way of encryption.
def LegacyCryptFunc(InputText):

    # Refresh the values.
    RefreshValuesFunc()

    # Create a new variable.
    Result = str()

    # Check if the InputText has any text.
    if InputText == str(""):
        # If enabled, trigger the function. And if disabled, wait for the user to get input.
        if TxTMode == True:
            TxtModeFunc()
        else:
            print("Please type the text in.")
            InputText = str(input()).upper()

    # Use while to check if the user pressed invalid keys or not.
    while True:
        # Wait for the user to get input.
        print("Please type the number you want to encrypt or decrypt.")
        InputKey = input()

        # Check if the user pressed invalid keys, if not, convert the variable to int.
        if not InputKey or InputKey == "0":
            print("Invalid key detected.")
        else:
            InputKey = int(InputKey)
            break

    # Do some fancy encryption or decryption
    for Letter in InputText:
        if Letter in AlphabetLegacy:
            Pos = AlphabetLegacy.index(Letter) + InputKey
            Pos = Pos % AlphabetLegacyLength
            Result = Result + AlphabetLegacy[Pos]
        else:
            Result += Letter

    # Print some stuff
    print("Crypted text: ")
    print()
    print(Result)
    print()
    print("Key: " + str(InputKey))

    # Print to wait for the user.
    print("Press any key to continue . . .")
    input()

    # Print three times again.
    print(); print(); print();

    # Trigger the menu function to go back.
    StartFunc()



# Function to create or read the config file.
def ConfigFunc():

    # Create a variable to read the config file.
    Loaded = Config.read(ConfigFile)

    # Check if the file got loaded or not.
    if not Loaded:
        # Create a new config file.
        Config["Settings"] = {
            "legacymode": "false",
            "txtmode": "false"
        }
        with open(ConfigFile, "w") as File:
            Config.write(File)
        print("New config file created.")
    else:
        # Print if it successfully loaded.
        print("Config file loaded successfully.")



# Function to refresh values.
def RefreshValuesFunc():

    # Globalize variables.
    global LegacyMode
    global TxTMode

    # Get the values from the config file.
    LegacyMode = Config.getboolean("Settings", "legacymode")
    TxTMode = Config.getboolean("Settings", "txtmode")



# Function for the TxTMode.
def TxtModeFunc():
    
    # Loop if FilePath is invalid.
    while True:
        # Open the file explorer from the operating system.
        FilePath = filedialog.askopenfilename(
            
            title="Select text file",
            filetypes=[("Text file", "*.txt")]
        )

        # Check if the user selected a file or not.
        if FilePath:
            # H A C K   T H E   F I L E .
            with open(FilePath, "r", encoding="utf-8") as File:
                # Read the file, store the data and close the file.
                Content = File.read()
                print("Selected file: " + FilePath)
                File.close()

                # Do some propaganda.
                InputText = Content

                # Check if legacy mode is enabled or not.
                if LegacyMode == True:
                    LegacyCryptFunc(InputText.upper())
                else:
                    CryptFunc(InputText)
                break
        else:
            # why?
            print("Something went wrong. Please try again.")
            time.sleep(1)



# Trigger functions.
ConfigFunc()
RefreshValuesFunc()
StartFunc()
