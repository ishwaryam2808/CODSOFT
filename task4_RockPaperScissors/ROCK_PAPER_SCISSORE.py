import random
flag=True
score={'user': 0, 'computer': 0}

while flag: 
    user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
    valid = ['rock', 'paper', 'scissors']
    if user_choice not in valid:
        print("Invalid choice! Try again.")
        continue
    else:
        print(f"You chose: {user_choice}") 
        computer_choice = random.choice(['rock', 'paper', 'scissors'])
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a tie!")
            
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
            (user_choice == 'paper' and computer_choice == 'rock') or \
            (user_choice == 'scissors' and computer_choice == 'paper'):     
            print("You win!")
            score['user'] += 1
        else:
            print("Computer wins!")
            score['computer'] += 1
    

    
    play_again = input("Play again? (y/n): ").lower()
    if play_again != 'y':
         flag = False
print("Final Scores:")
print(f"User: {score['user']} | Computer: {score['computer']}")

if score['user'] > score['computer']:
    print("Congratulations! You are the overall winner!")           
elif score['user'] == score['computer']:
    print("It's a tie overall! Well played!") 
else:
    print("Computer is the overall winner! Better luck next time!") 