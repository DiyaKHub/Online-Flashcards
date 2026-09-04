import time
import random 
def intro():
    print("Quizbot~ ")
def game():
    points = 0
    print ("How many question do you want to make?")
    numberofQ = input()
    numberofQ = int(numberofQ)
    print("How many number of questions do you want your 'quiz' to be?")
    run = input()
    run = int(run)

    print("__________________________________________")
    print ( "Provide the questions and answers (preferabbly answers in numbers or one word format)")
    time.sleep(2) 
    
    questions = []
    for  i in range (numberofQ):
        print ("Question " + str(i + 1))
        questions.append(input())
        
    answers = []
    for  i in range (numberofQ):
        print ("Answer " + str(i + 1) )
        answers.append(input().lower())

    print("________________________________")  
    
    for i in range (run): 
        value = random.randint(0, numberofQ-1) 
        
        print ("Question: " + questions[value])
        print ("Your solution: ")
        userAnswer = input().lower()
        time.sleep(2) 
        print ( "___________________________________")
        print ("Correct Solution: " + answers[value])
        if (userAnswer == answers[value]):
            points = points + 1
            time.sleep(2) 
            print("Correct! Points: " + str(points))
            print ( "___________________________________")
        else:
            time.sleep(2) 
            print("Incorrect. Points remain: " + str(points))
            print ( "___________________________________")
    
    time.sleep(2) 
    print("Total Points: " + str (points))
            
 
game()

print('Do you want to continue?')
print('Answer yes or no:')
answer = input().lower()
if answer == "no":
    print("Thank you for using!")
    time.sleep(2) 
    exit()
if answer == "yes":
    game()

    
    
    
