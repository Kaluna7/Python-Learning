print("Welcome to Treasure Island.Your mission is to find the treasure.")
ques1 = input("left or right?")

if( ques1 == "left"):
   ques2 = input("swim or wait?")
   if(ques2 == "wait"):
      ques3 = input("witch door? red,blue,yellow?")
      if(ques3 == "yellow") :
         print("U can take the treasure")
      elif(ques3 == "blue") :
         print("Monster eat u")
      elif(ques3 == "red"):
         print("Demon take ur soul")
      else : print("That's not ur luck")
   else : print("U has been slain")
else : print("Game Over")