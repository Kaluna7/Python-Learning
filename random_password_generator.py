letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = ['!','@','#','$','%','*','&','?']
ques = ['1. 6 Characters', '2. 8 Characters' , '0. Exit']


x = int
while x < len(ques) :
    print('Choose by numbers option below for generate random password!')
    for i in ques:
        print(i)
    user_input = input (x)
    if x == 0:
        print("thanks")
        break
