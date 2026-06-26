import random
from stages import stages
from word_list import words
lives = 6
word_chosen = random.choice(words) 
print(word_chosen)
display=[]
for i in range(len(word_chosen)):
    display+='_'
print(display)
game_over=False
while not game_over:
    guessed=input("guess the letter:").lower()
    for j in range(len(word_chosen)):
        letter=word_chosen[j]
        if letter==guessed:
          display[j]=guessed
    print(display)
    if guessed not in word_chosen:
      lives-=1
      if lives==0:
        game_over=True
        print("you lose")
    if'_' not in display:
        game_over=True
        print("you won")
    print(stages[lives])
