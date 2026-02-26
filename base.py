##starting point for our awesome game

## --------------------- Things to add (If you think of more things add them here, also remove things you finish adding) ---------------------- 
""" - Add data set for the questions with categories or csv file with the data 
    - Add the rest of the user inputs and output it with the write_options method
    - Show the questions and compare user input with the correct answer to update user score and q_num
"""

import random
import json ## module for accessing our "game database"-- please see "questions.json" ##Note: JSON does not support comments, I am adding a blank JSON template at the bottom of this code.

class TriviaGame:        
   def __init__(self):
      self.score = 0
      self.question_num = 0
      self.running = True
      self.questions = []
      ##load JSON database w/ some rudimentary error handling
      try:
         with open('questions.json', 'r') as file:
            self.questions = json.load(file)
            random.shuffle(self.questions) #shuffle questions deck
      except json.decoder.JSONDecodeError:
         print("Please validate questions database")
         self.running = False
      except FileNotFoundError:
         print("Error: question file not found!")
         self.running = False
   def display_current_question(self):
      if self.question_num >= len(self.questions):
         print(f"\nNo more questions! Final Score: {self.score}/{len(self.questions)}")
         self.running = False
         return
      current_q = self.questions[self.question_num]
      print(f"---Question {self.question_num + 1}---")
      print(current_q['question'])
      self.current_mapping = {}
      letters = ['A', 'B', 'C', 'D']
      for idx, option in enumerate(current_q['choices']):
         letter = letters[idx]
         print(f"{letter}: {option}")
         self.current_mapping[letter] = option
   def handle_input(self, user_in):
      user_in = user_in.upper().strip()

      if user_in.lower() == 'q':
         self.quit_game
         return
      if user_in in self.current_mapping:
         chosen_answer = self.current_mapping[user_in]
         correct_answer = self.questions[self.question_num]['answer']

         if chosen_answer == correct_answer:
            print("Correct!")
            self.score += 1
         else:
            print(f"Wrong! The answer was {correct_answer}.")
         
         self.question_num += 1
      else:
         print("Invalid input. PLease choose A, B, C, D or 'q' to quit.")
      #Methods below are all the methods for the self.command dictionary.
   def quit_game(self):
         print(f"\nHope you had fun! Final Score: {self.score}")
         self.running = False

         # def write_options(self):
         #    for key in self.commands.keys():
         #       print(key + ": Exit the game")

         
         # def user_input(self, letter) -> str:
         #    self.write_options()
         #    if letter in self.commands:
         #          self.commands[letter]()
         
         #Rough sketch could be wrong but will help with scalability.
         # self.commands = {
         # "q": self.quit_game, #Quit game
         # #"a": choose_a, 
         # #"b": choose_b,
         # #"c": choose_c,
         # #"d": choose_d
         # }

game = TriviaGame()

while game.running:
   game.display_current_question()
   if game.running:
         choice = input("\nYour Answer: ")
         game.handle_input(choice)


   # print("This is a placeholder message until we have questions")
   # print("--------------") # Added this cause I thought a seperater between the key options and questions is a good add.

##JSON Blank Template. JSON inputs are comma seperated.
"""

{
    "question": "",
    "choices": [],
    "answer": "",
    "topic": ""
},




"""