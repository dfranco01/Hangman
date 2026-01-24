from execution import Show
# LESSON: circular imports
# 'space doesn't count as an element, it seperates characters
# Dont experiment with new ideas because they might become fundamental to the logic
def main():

    caller = Show()
    
    # Introduction to the user
    print("Welcome to hangman! You have 6 attempts to correctly guess the word!")
    print(f'The word to be guessed is 3 letters: {caller.word_arr[0]}{caller.word_arr[1]}{caller.word_arr[2]}')
    print("Full hangman as shown")
    print("  O  ")
    print("/ | \\")
    print("/   \\")
    print("Empty hangman as shown: ")
    caller.update_hangman("")
    print(caller.word)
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
    
    print("Congratulations! You did it!")
        
        

if __name__ == "__main__":
    main()
