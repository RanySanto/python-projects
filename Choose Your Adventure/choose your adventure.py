name = input('What is your name?')
answer = input('You go down a dirt road and at the end has paths, you choose left or right?')
if answer.lower() == 'left':
    answer = input('You follow the path end in a river, you can swim across or can walk around')
    if answer == 'swim':
        print('A aligator eats you, you lose')
    elif answer == 'walk around':
        print('You walk along the river and run out of water, you lose')
    else:
        print('Not a valid option, you lose')
elif answer.lower() == 'right':
    answer = input('You follow the path end in a bridge, you cross or go back?')
    if answer == 'cross':
        answer = input('The bridge wobble but you still cross, at the end you find a stranger, you talk to him? (yes/no)')
        if answer == 'yes':
            print('You talk to him and he give you coins, you win the game!')
        elif answer == 'no':
            print('You ignored him, he is offended, you lose!')
        else:
            print('Not a valid option, you lose')
    elif answer == 'back':
        print('You go back but runs out of water, you lose!')
    else:
            print('Not a valid option, you lose')
else:
            print('Not a valid option, you lose')