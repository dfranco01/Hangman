import random
import math

class Show:
    attempts = 6

    # words that are open for play, & selecting a random word for the match
    char_arr = ["bad", "gym", "eat", "one", "two", "ten", "fun", "war", "day", "eel"]
    # word from list randomly selected for the match
    word = char_arr[math.floor(random.random() * len(char_arr))]

    #This list represents the word that the user will be guessing
    word_arr = ["#", "#", "#"]
    answer_arr = word.split()

    # The Emtpy Hangman
    arr = [
        [" ", "#", " "],
        ["#", "#", "#"],
        ["#", " ", "#"]
    ]

    def update_word(self, position, letter):
        Show.word_arr[position] = letter
        return Show.word_arr
    
    def update_hangman(self, *life):
        #switch, depending on the number passed in, determines which life gets taken
        match life[0]:
            case 6:
                print(Show.arr[0][0], "O", Show.arr[0][2])
                print(Show.arr[1][0], Show.arr[1][1], Show.arr[1][2])
                print(Show.arr[2][0], Show.arr[2][1], Show.arr[2][2])
            case 5:
                print(Show.arr[0][0], "O", Show.arr[0][2])
                print("/", Show.arr[1][1], Show.arr[1][2])
                print(Show.arr[2][0], Show.arr[2][1], Show.arr[2][2])
            case 4:
                print(Show.arr[0][0], "O", Show.arr[0][2])
                print("/", Show.arr[1][1], "\\")
                print(Show.arr[2][0], Show.arr[2][1], Show.arr[2][2])
            case 3:
                print(Show.arr[0][0], "O", Show.arr[0][2])
                print("/", "|", "\\")
                print(Show.arr[2][0], Show.arr[2][1], Show.arr[2][2])
            case 2:
                print(Show.arr[0][0], "O", Show.arr[0][2])
                print("/", "|", "\\")
                print("/", Show.arr[2][1], Show.arr[2][2])
            case 1:
                print(Show.arr[0][0], "O", Show.arr[0][2])
                print("/", "|", "\\")
                print("/", Show.arr[2][1], "\\")
            case _:
                print(Show.arr[0][0], Show.arr[0][1], Show.arr[0][2])
                print(Show.arr[1][0], Show.arr[1][1], Show.arr[1][2])
                print(Show.arr[2][0], Show.arr[2][1], Show.arr[2][2])
        
    def check(self, user_position, user_letter, lives):
        # checking to see if the entered letter is within the secret word
        # if not, update the hangman, if so, move on the next check
        if(all(user_letter != i for i in Show.word)):
            Show.attempts = Show.attempts - 1
            Show.update_hangman(self, lives)
            print("Oh no! You've lost a life.")
            Show.hint(self)
            return
        else:
            user_position = int(user_position) - 1
            location = Show.word.index(user_letter)
            # checking if the letter is in the right position
            # if so, update the hidden word, if not, update the hangman
            if (location == user_position):
                print("Great work!")
                print(Show.update_word(self, user_position, user_letter))
                return
            else:
                Show.attempts = Show.attempts - 1
                Show.update_hangman(self, lives)
                print("Oh no! You've lost a life.")
                Show.hint(self)
                return
    
    def check_win(self):
        return (all("#" != i for i in Show.word_arr))
    
    def hint(self):
        # when a wrong choice is made, a hint is provided to assist the player
        match Show.word:
            case "bad":
                print("HINT: Of poor quality or a low standard")
            case "gym":
                print("HINT: A place for physical education")
            case "eat":
                print("HINT: To chew and ingest food")
            case "one":
                print("HINT: meaning singular")
            case "two":
                print("HINT: A synonym for binary")
            case "ten":
                print("HINT: A two digit numbers whose digits make up the binary number system")
            case "fun":
                print("HINT: To have a good time")
            case "war":
                print("HINT: A state of armed conflict")
            case "day":
                print("HINT: When the sun is up")
            case "eel":
                print("HINT: A snake like fish with an elongated body")
            

            

        