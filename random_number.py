import random


random_string = random.randint(1,2)
if random_string == 1 :
    print("Head")
else : print("Tails")


name = ["kaluna","eno","ying"]
print(random.choice(name))


fruits = ["Strawberries", "Nectarines", "Apples", "Grapes", "Peaches", "Cherries", "Pears"]
vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes"]
 
dirty_dozen = [fruits, vegetables]
 
print(dirty_dozen[1][1])