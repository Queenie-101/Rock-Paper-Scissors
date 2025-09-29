import tkinter as tk
import random
#game options
options=["Rock","Paper","Scissors"]
#play function-main function
def play(choice):
    global player_score,computer_score,ties
    #computer choice
    computer_choice=random.choice(options)
    #update the labels to show what each player has chosen
    player_label.config(text="You:"+choice)
    computer_label.config(text="Computer:"+computer_choice)
    if choice ==computer_choice:
        result_label.config(text="It's a Tie!")
        ties+=1
    elif(choice=="Rock" and computer_choice=="Scissors")or(choice== "Paper" and computer_choice== "Rock")or(choice== "Scissors" and computer_choice== "Paper"):
        result_label.config(text="You Win!")
        player_score+=1
    else:
        result_label.config(text="Computer Wins!")
        computer_score+=1
    score_label.config(text=f"Platyer:{player_score} Computer:{computer_score}")
def reset():
    global player_score,computer_score,ties
    player_score=0
    computer_score=0
    ties=0
    player_label.config(text="You:")
    computer_label.config(text="Computer:")
    result_label.config(text="Make your move")
    score_label.config(text="Player=0 Computer=0 Ties=")
#main window
root=tk.Tk()
root.title("Rock Paper Scissor")
score_label=tk.Label(root,text="Player:0 Computer:0 Ties:0",font=("Ariel",16))
player_label=tk.Label(root,text="You",font=("Ariel",16))
computer_label=tk.Label(root,text="Computer",font=("Ariel",16))
result_label=tk.Label(root,text="Make your Move",font=("Ariel",16))
player_label.pack()
computer_label.pack()
result_label.pack(pady=10)
#buttons
rock_btn=tk.Button(root,text="Rock",width=12,command=lambda:play("Rock"))
paper_btn=tk.Button(root,text="Paper",width=12,command=lambda:play("Paper"))
scissors_btn=tk.Button(root,text="Scissors",width=12,command=lambda:play("Scissors"))
rock_btn.pack(pady=3)
paper_btn.pack(pady=3)
scissors_btn.pack(pady=3)
reset_btn=tk.Button(root,text="Reset",command=reset)
reset_btn.pack(pady=10)
root.mainloop()