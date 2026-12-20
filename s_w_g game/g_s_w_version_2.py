import random

def get_computer_choice():
    return random.choice([1 ,-1 ,0])
def check_winner(user, computer):
    if user == computer:
        return "Draw"
    if (computer == 1 and user == -1) or \
        (computer == -1 and user == 0) or \
        (computer == 0 and user == 1):
        return "computer"
    else:
        return "user"
def play_game():
    print('''==================================
CYBER EMPIRE SNAKE WATER GUN
==================================''')
    choices = {"s": 1, "g": 0, "w": -1 }
    revdict = {1: "Snake", 0: "Gun", -1: "Water"} 
    user_score = 0 
    comp_score = 0 
    round_num = 1
    max_rounds = 5

    while round_num<= max_rounds:
        print(f"----Round {round_num}---- ")
        user_input = input("Enter your choice(s for snake , w for water , g for gun): ").lower()
        if user_input not in choices:
         print("Invalid Choice! Please enter s, w or g.")
         continue
        user_choice = choices[user_input]
        computer_choice = get_computer_choice()
        print(f"you choose {revdict[user_choice]}")
        print(f"computer choice {revdict[computer_choice]}")
        result = check_winner (user_choice , computer_choice)
        
        if result == "Draw":
            print("🤝 It's a Draw!")
        elif result == "user":
            print("🎉 You Win this round!")
            user_score += 1
        else:
            print("😢 Computer Wins this round!")
            comp_score += 1

        if round_num == max_rounds:
            print("All round is completed")
            break
        choose = input("Do you want to play next round? (y/n): ").lower()
        if choose != 'y':
          print("\nGame exited by user.")
          break           
        round_num += 1
    print("\n==================================")
    print("           GAME OVER              ")
    print("==================================")
    print(f"Final score -> your score {user_score} and comupter score {comp_score}")
    if user_score > comp_score:
            print("🏆 Congratulations! You won the match!")
    elif comp_score > user_score:
            print("🤖 Computer won the match! Better luck next time.")
    else:
            print("🤝 The overall match is a Draw!")
            
play_game()
   

