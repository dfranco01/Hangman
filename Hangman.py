from execution import Show
def main():

    caller = Show()
    
    # Introduction to the user
    print("Welcome to hangman! You have 6 attempts to correctly guess the word! Please follow all instructions")
    print(f'The word to be guessed is 3 letters: {caller.word_arr[0]}{caller.word_arr[1]}{caller.word_arr[2]}')
    print("Full hangman as shown")
    print("  O  ")
    print("/ | \\")
    print("/   \\")
    print("Empty hangman as shown: ")
    caller.update_hangman("")
    
    lives = 6
    while(True):
        guess = input("Take your best guess! Enter a position (1-3), space, then a letter: ")
        guess_arr = guess.split()
        guess_position = guess_arr[0]
        guess_letter = guess_arr[1]
        caller.check(guess_position, guess_letter, lives)
        lives -= 1

        if(lives == 0):
            print("Unfortunately you have lost :(")
            exit()
        if(caller.check_win()):
            break

       # ask_hint = input("Would you like to see the hint? Enter 1 for yes, anything other number for no: ")
        #if(int(ask_hint) == 1):
         #   caller.hint()
    
    print("Congratulations! You did it!")
        
        

if __name__ == "__main__":
    main()
