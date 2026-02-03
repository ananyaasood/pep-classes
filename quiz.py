file_name="High_score.txt"
score=0
high_score=0

#load high score
def load_high_score():
    global high_score
    try:
        #open file in read mode
        file=open(file_name,"r")
        lines=file.readlines()
        file.close()
        
    except:
        pass

#save high score
def save_high_score():
    #open the file in write mode
    file=open(file_name,"w")
    file.write(str(high_score))
    file.close()

#play quiz
def play_quiz():
    global score
    question=["What is output of print(2+3)?","Which datstype stores true/false?","Which keyword is used to fetch global variable in the function?"]
    answer=["5","bool","global"]
    for i in range(len(question)):
        print("\nQ. ",question[i])
        user_answer=input("Your answer: ")
        if user_answer == answer[i]:
            score=score+1
            print("Yes, Your answer is Correct!")
        else:
            print("Ops, wrong answer!")

#main program
def main():
    global high_score
    load_high_score()
    name=input("Enter your Name: ")
    #start quiz
    play_quiz()
    print("\nQuiz is over")
    print(name," your score is: ",score)
    if score>high_score:
        high_score=score
        save_high_score()
    else:
        print("High score is: ",high_score)

main()


    


    

            
        
