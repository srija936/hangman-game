import random
word_list=["peacock","blueberry","violet","rainbow","wonderful"]
word_chosen=random.choice(word_list)
print(word_chosen)
present=[]
for i in range(len(word_chosen)):
    present+='_'
print(present)
game_over=False
while not game_over:
    guess=input("guess the letter:")
    for j in range(len(word_chosen)):
        letter=word_chosen[j]
        if letter==guess:
          present[j]=guess
if guess not in word_chosen:
    lives-=1
    if lives==0:
        game_over=True
        print("lost")
    if'_' not in present:
        game_over=True
        print("won")
