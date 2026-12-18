import random


rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

hash_table={0:rock, 1:paper, 2:scissors}
#Take choice input from the user
user_choice = int(input("What will you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors:\n"))
#print the ascii images
if user_choice == 0 or user_choice==1 or user_choice==2:
    print(user_choice)
    print(hash_table[user_choice])

#Make sure user_choice entered is valid for the game to proceed
if user_choice <=2 and user_choice>=0: #user choice validation check
    #Take random input from 0-2 from the computer
    computer_choice = random.randint(0,2)
    print(computer_choice)
    #print the ascii images
    if computer_choice == 0 or computer_choice == 1 or computer_choice == 2:
        print(hash_table[computer_choice])


    #for each choice entered by user computer makes a choice and it decided whether you win lose or it's draw
    if user_choice == computer_choice: #logic for game draw
            print("It's a Draw!!!")

    if user_choice == 0: #All the computer choices outcome for user_choice=0
        if computer_choice == 1:
            print("You Lose!!!")
        elif computer_choice == 2:
            print("You Win!!!")

    elif user_choice == 1: #All the computer choices outcome for user_choice=1
        if computer_choice == 0:
            print("You Win!!!")
        elif computer_choice == 2:
            print("You Lose!!!")

    elif user_choice == 2: #All the computer choices outcome for user_choice=2
        if computer_choice == 0:
            print("You Lose")
        elif computer_choice == 1:
            print("You win")
#If not a valid choice of 0, 1 or 2 the game won't proceed and ask you to enter valid choice
else:
    print("Please enter the correct input: 0, 1 or 2") 
