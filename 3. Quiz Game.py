questions = [
    {"question" : "Pakistan ka Capital Kia hai?" ,"answer" : "Islamabad"},
    {"question" : "Python Kisne banayi?" , "answer" : "gvr"},
    {"question" : "2 + 2 Kitne hote hai?" , "answer" : "4"}
]

new_que = input("Do you want to add a new question? (Yes/No)")

if new_que.lower() == "Yes":
    add_que = input("Write a new question :")
    add_ans = input("Write a new answer :")
    questions.append({"question" : add_que , "answer " : add_ans})

score = 0

for q in questions:
    user_input = input(q["question"] + " ")

    if user_input.lower() == q["answer"].lower():
        score =  score +1

print("Total Score :",score)
