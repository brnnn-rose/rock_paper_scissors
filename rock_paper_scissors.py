import random

game_options = ['rock', 'paper', 'scissors']

while True:
    user_choice = input('Rock, Paper, Scissors? \nOr press Enter to quit!\n').lower()

    if user_choice in game_options:
        print(f'You chose: ', user_choice)
        print('\nNow I will choose...')
        my_choice = random.choice(game_options)
        print(my_choice)

        if my_choice == user_choice:
            print("It's a tie!")
            break
        elif my_choice == 'rock' and user_choice == 'paper':
            print('Paper beats Rock... YOU WIN!')
            break
        elif my_choice == 'rock' and user_choice == 'scissors':
            print('Rock beats Scissors... I WIN!!')
            break
        elif my_choice == 'paper' and user_choice == 'rock':
            print('Paper beats Rock... I WIN!!')
            break
        elif my_choice == 'paper' and user_choice == 'scissors':
            print('Scissors beats Paper... YOU WIN!')
            break
        elif my_choice == 'scissors' and user_choice == 'rock':
            print('Rock beats Scissors.. YOU WIN!')
            break
        elif my_choice == 'scissors' and user_choice == 'paper':
            print('Scissors beats Paper... I WIN!')
            break
        else:
            continue

    elif user_choice == '':
        print('See Ya!')
        break

    else:
        print('Please enter a valid option!\n')



    