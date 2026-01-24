import random
import math

class Show:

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
        if(all(user_letter != i for i in Show.word)):
            Show.update_hangman(self, lives)
            return
        else:
            user_position = int(user_position) - 1
            location = Show.word.index(user_letter)
            if (location == user_position):
                print(Show.update_word(self, user_position, user_letter))
                return
            else:
                Show.update_hangman(self, lives)
                return
    
    def check_win(self):
        return (all("#" != i for i in Show.word_arr))
            

            

        