import random


rock = "rock"
paper = "paper"
scissor = "scissor"


player = int(input("Choose 0:rock,1:paper,2:scissor"))
if player == 0 :
    print(rock)
elif player == 1 :
    print(paper)
elif player == 2 : 
    print(scissor)

computer = random.randint(0,2)
if computer == 0 :
    print(rock)
elif computer == 1 :
    print(paper)
else : print(scissor)


if player > computer :
    print("Player win")
elif player == computer :
    print("Draw")
elif player < computer :
    print("Computer win")
else: print("Wrong Input")
