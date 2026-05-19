from questions import questions

def quiz_game(questions):
    points = 0
    questionIndex = 0
    def check_answer(questions):
        nonlocal points
        nonlocal questionIndex
        while not questionIndex == len(questions):
            print('Start of the quiz\n')
            print(f'Question {questionIndex+1}\n')
            player_answer = input(questions[questionIndex]['question'])
            answer = questions[questionIndex]['answer']
            if int(player_answer) == answer:
                print("Correct")
                points += 1
                questionIndex += 1
                return check_answer(questions)
            else:
                print('Incorrect')
                questionIndex += 1
                return check_answer(questions)
        else:
            print(f"End of the quiz, you score was: {points} points")
    check_answer(questions)
    
        
quiz_game(questions)

print(len(questions))