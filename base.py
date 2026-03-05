##starting point for our awesome game

## --------------------- Things to add (If you think of more things add them here, also remove things you finish adding) ---------------------- 
""" 
   - I think our handle input might need some tweaking maybe seems kind of hard coded for answering questions would it be possible to have it so,
   the commands[a,b,c,d] can be used not only to answer questions but also to pick the genre. For now they have to type it out.
   
   - Also currently the user cannot quit from the genre selection, Quitting is only available when the question is on screen.
   
   - The Game Ends when the user finishes all questions, instead add a choose to either end the game with q or continue with a different genre
   
   - Add error handling to prompt the user to enter a correct genre when inputted incorrectly instead of terminating game.
"""

import random
import json ## module for accessing our "game database"-- please see "questions.json" ##Note: JSON does not support comments, I am adding a blank JSON template at the bottom of this code.
import getch ##single char input lib
from playsound3 import playsound

class TriviaGame:        
   def __init__(self):
      self.score = 0
      self.question_num = 0
      self.running = True
      self.questions = []
      ##load JSON database w/ some rudimentary error handling
      try:
         with open('questions.json', 'r') as file:
            self.questions = json.load(file) # This deck should never change only genre_questions deck should
            
      except json.decoder.JSONDecodeError:
         print("Please validate questions database")
         self.running = False
         
      except FileNotFoundError:
         print("Error: question file not found!")
         self.running = False
      
   def sort_questions(self,genre_in): # Makes new deck that will be output and should be cleared everytime a new genre is selected
      self.genre_questions = []
      self.question_num = 0
      genre_in = self.current_genre[genre_in]

      for item in self.questions:
         if item["topic"] == genre_in:
            self.genre_questions.append(item)
      random.shuffle(self.genre_questions) # New shuffle since this is the deck that will be output
      self.display_current_question()
      
         
   def display_current_question(self):
      if self.question_num >= len(self.genre_questions):
         self.quit_game()
         return 
      
      current_q = self.genre_questions[self.question_num]
      print(f"\n---Question {self.question_num + 1}---")
      print(current_q['question'])
      self.current_mapping = {}
      letters = ['A', 'B', 'C', 'D']
      
      for idx, option in enumerate(current_q['choices']):
         letter = letters[idx]
         print(f"{letter}: {option}")
         self.current_mapping[letter] = option
      print(f"\nQ: To exit the game") # Option so user knows that they can exit the game
         
   def intro_Message(self):
      self.available_genres = set() # This is to remove duplicates from the .json when showing user the genre options
      numbers = [1,2,3,4,5,6,7,8]
      self.current_genre = {}
      
      for item in self.questions:
         self.available_genres.add(item["topic"])
      self.available_genres = sorted(self.available_genres) # Makes it into a sorted list
      
      print("Welcome to the Trivia Game! Please choose a genre below to start")
      for idx, genre in enumerate(self.available_genres):
         number = numbers[idx]
         print(f"{number}: {genre}")
         self.current_genre[number] = genre
      
         
   def handle_input(self, user_in):
      user_in = user_in.upper().strip()

      if user_in.lower() == 'q':
         self.quit_game()
         return
      
      if user_in in self.current_mapping:
         chosen_answer = self.current_mapping[user_in]
         correct_answer = self.genre_questions[self.question_num]['answer']

         if chosen_answer == correct_answer:
            print("Correct!")
            self.score += 1
            playsound("ding.mp3")
         else:
            print(f"Wrong! The answer was {correct_answer}.")
            playsound("buzz.mp3")
         
         self.question_num += 1
      else:
         print("Invalid input. PLease choose A, B, C, D or 'q' to quit.")
      self.display_current_question()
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
   game.intro_Message()
   print("\nPick a genre")
   genre_input = int(getch.getch())
   game.sort_questions(genre_input)

   while  game.running and game.question_num < len(game.genre_questions):
      print("\nYour Answer:")
      choice = getch.getch()
      game.handle_input(choice)

##JSON Blank Template. JSON inputs are comma seperated.
"""

{
    "question": "",
    "choices": [],
    "answer": "",
    "topic": ""
},




"""