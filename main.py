from tkinter import *
import requests
import html
##----------------------------------------------------------------------------------##
AMOUNT = 30
CATEGORY = 15 # videogames #
DIFFICULTY = "easy"
##----------------------------------------------------------------------------------##
current_score = 0
current_question = 0
remaining_question = AMOUNT
##----------------------------------------------------------------------------------##
parameters = {
    "amount" :AMOUNT,
    "category":CATEGORY,
    "difficulty":DIFFICULTY,
    "type" : "boolean"
}
connection = requests.get(url="https://opentdb.com/api.php?",params=parameters).json()
 
##----------------------------------------------------------------------------------##
def remaining_caculate():
    global remaining_question
    remaining_question = AMOUNT-current_question
    remaining_text.config(text=f"Remaining: {remaining_question}")
    
def get_question():
    global question,answer
    question = connection["results"][current_question]["question"]
    question = html.unescape(question)
    answer = connection["results"][current_question]["correct_answer"]
    
def next_question():
    global current_question
    current_question+=1
    remaining_caculate()
    try:
        get_question()
        canvas.itemconfig(tagOrId=canvas_question,text=question)
        score_text.config(text=f"Score: {current_score}")
    except(IndexError):
        canvas.itemconfig(tagOrId=canvas_question,text=f"finished !\n\nYour Score: {current_score}")
        score_text.config(text=f"Score: {current_score}")


def answer_is_correct():
    global current_score
    if remaining_question==0:
        pass
    else:
        if answer == "True":
            current_score += 1 
            next_question() 
        else:
            next_question() 
        
def answer_is_false():
    global current_score
    if remaining_question==0:
        pass
    else:
        if answer == "False":
            current_score += 1
            next_question() 
        else:
            next_question()  
##----------------------------------------------------------------------------------##
window = Tk()
window.config(padx=20,pady=10,bg="SlateBlue4")
window.title("Quizzler")
correct_photo = PhotoImage(file="UI/true.png")
false_photo = PhotoImage(file="UI/false.png")

score_text=Message(text=f"Score: {current_score}",bg="SlateBlue4",foreground="white",font=("",10,"bold"),width=90)
score_text.grid(row=1,column=2,padx=10,pady=10)


remaining_text=Message(text=f"Remaining: {remaining_question}",bg="SlateBlue4",foreground="white",font=("",10,"bold"),width=100)
remaining_text.grid(row=1,column=1,columnspan=1,padx=10,pady=10)
remaining_caculate()

get_question()
canvas = Canvas(width=350,height=400,bg="white")
canvas_question = canvas.create_text(175,190,text=question,fill="black",font=("",20,""),width=300,anchor="center")
canvas.grid(row=2,column=1,columnspan=2,padx=20,pady=20)


correct_button = Button(image=correct_photo,command=answer_is_correct,highlightthickness=0)
correct_button.grid(row=3,column=1,padx=20,pady=20)

false_button = Button(image=false_photo,command=answer_is_false,highlightthickness=0)
false_button.grid(row=3,column=2,padx=20,pady=20)

window.mainloop()
##----------------------------------------------------------------------------------##
