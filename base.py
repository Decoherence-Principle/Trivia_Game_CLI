##starting point for our awesome game


## --------------------- Things to add (If you think of more things add them here, also remove things you finish adding) ---------------------- 
""" - Add data set for the questions with categories or csv file with the data 
    - Add the rest of the user inputs and output it with the write_options method
    - Show the questions and compare user input with the correct answer to update user score and q_num
"""


import random


class TriviaGame:
     """Initializes users score and question number so we can easily just update it.
        Could add more to it, just not sure what else is needed at current moment."""
        
     def __init__(self,score = 0, q_num = 0):
        self.score = score
        self.question_num = q_num
        self.running = True
#Rough scetch could be wrong but will help with scalability.
        self.commands = {
        "q": self.quit_game, #Quit game
        #"a": choose_a, 
        #"b": choose_b,
        #"c": choose_c,
        #"d": choose_d
        }
        
     def write_options(self):
        for key in self.commands.keys():
            print(key + ": Exit the game")
    
#Methods below are all the methods for the self.command dictionary.
     def quit_game(self) -> bool:
        self.running = False
    
     def user_input(self, letter) -> str:
        self.write_options()
        if letter in self.commands:
            self.commands[letter]()
        
    
   

 
game = TriviaGame()
while game.running:
    print("This is a placeholder message until we have questions")
    print("--------------") # Added this cause I thought a seperater between the key options and questions is a good add.
    game.write_options()
    letter = input("\n")
    game.user_input(letter)
    