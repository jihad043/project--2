import random
itrm_list=[ 'Rock ','paper','scissor']

user_choice= input( 'entr your move  . rock ,paper ,scissor : ').lower()

computer_choice =random.choice(itrm_list)
print (f'user choice ={user_choice}, computer choice ={computer_choice}')

if user_choice == computer_choice:
    print ( '  choice smae ')
    
elif user_choice  == 'rock':
    if computer_choice == 'paper ':
        print ('computer win' )
    else :
        print ( ' you win ')
    
elif user_choice == "paper ":
    if computer_choice== 'scissor' :
        print (' computer win ')
    else :
        print ( " you win ")
        
elif user_choice == "scissor ":
    if computer_choice == "rock":
        print (" computer win ")
    else : 
        print ( ' you win ')