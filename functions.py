import time
import winsound

frequency = 1500  # beep frequency (not used directly here, can be changed)

# Check if the text contains only valid characters (in the dictionary) or spaces
def verify_text(text, my_dict):
    for letters in text:
        if letters not in my_dict and letters != " ":
            return 1
    return 0

# Main function that prints the text in Morse code and plays sounds
def program(text, my_dict, answer):
    if answer == 0:
        for letter in text:
            print(f"{my_dict[letter]}", end="   ", flush=True)  # display Morse code
            if letter == " ":
                time.sleep(0.7)  # longer pause between words
            else:
                for character in my_dict[letter]:  # go through each dot and dash
                    if character == ".":
                        winsound.Beep(1000, 100)  # short beep for dot
                    else:
                        winsound.Beep(1000, 300)  # long beep for dash
                    time.sleep(0.1)  # small pause between Morse symbols
                time.sleep(0.3)  # pause between letters
    else:
        print("\nINVALID CHARACTER!")