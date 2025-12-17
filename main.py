import os
import json

file_name="question.json"

def load_data():
    if not os.path.exists(file_name):
        return []
    with open(file_name,"r",encoding="utf-8") as f:
        return json.load(f)
    
def ask_question():
    questions=load_data()
    count=0
    correct_answer=0
    amount=[100,200,300,500,1000,2000,4000,8000,16000,32000,64000,125000,250000,500000,1000000]
    main_amount=0

    if not questions:
        print("No questions found!\n")
        return
    
    
    for i in questions:
        while True:
            print('''
=========================
        MAIN MENU
=========================
1. Next Question.
2. Quit The Game.
''')
            if count >= 5:
                main_amount=1000
                print(f"Now if you answer incorrectly, you will get {main_amount}$\n")
            elif count >= 10:
                main_amount=32000
                print(f"Now if you answer incorrectly, you will get {main_amount}$\n")
            elif count == 15:
                print(f"Now if you answer incorrectly, you will get {main_amount}$")
                main_amount=1000000
                print(f"If you can answer this question, you will win {main_amount}$\n")

            choice = input("Choose Option: ")
            print()

            if choice.strip() == "1":
                break
            elif choice.strip() == "2":
                main_amount=amount[correct_answer-1]
                print(f"Congratulations,You have now win ${main_amount}\n")
                return main_amount
            else:
                print("Invalid option! Please choose 1 or 2.\n")
                
        count+=1
        print(f"Question {count}: {i['question']}\n")

        for option in i['options']:
            print (option)
        print()

        user_answer=answer()

        if user_answer == i["answer"]:
            print("\\\\___Congratulation the answer in correct.___//\n")
            correct_answer+=1
                
        elif user_answer != i["answer"]:
            return print(f"Wrong! The correct answer is {i['answer']}\n\nCongratulations,You have now win ${main_amount}\n")
        
def answer():
    options=["A","B","C","D"]
    while True:
        answer = input("Choose the option: ").upper().strip()
        print()
        if answer in options:
            return answer.upper().strip()
        else:
            print("Invalid option! Please choose A, B, C, or D.\n")

if __name__=="__main__":
    ask_question()