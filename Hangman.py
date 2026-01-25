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
    print(caller.word)
    
    # Game flow
    #lives = 6
    while(True):
        guess = input("Take your best guess! Enter a position (1-3), space, then a letter: ")
        guess_arr = guess.split()
        guess_position = guess_arr[0]
        guess_letter = guess_arr[1]
        caller.check(guess_position, guess_letter, caller.attempts)
        #lives -= 1

        #check to see if player lost
        if(caller.attempts == 0):
            print("Unfortunately you have lost :(")
            exit()
        # check to see if win has been reached
        if(caller.check_win()):
            break

     
    
    print("Congratulations! You did it!")
        
        

if __name__ == "__main__":
    main()
