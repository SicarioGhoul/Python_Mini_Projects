import art
import game_data
import random
Game = True
score = 0
A = random.choice(game_data.data)
game_data.data.remove(A)
while Game and len(game_data.data) > 0:
    print(art.logo)
    print(f"Compare A: {A['name']}, {A['description']}, {A['country']}")
    print(art.vs)
    B = random.choice(game_data.data)
    game_data.data.remove(B)
    print(f"Against B: {B['name']}, {B['description']}, {B['country']}")
    choice = input("Who has more followers 'A' or 'B' ? ")
    if choice == 'A' and A['follower_count'] > B['follower_count']:
        score += 1
        A = B
    elif choice == 'B' and B['follower_count'] > A['follower_count']:
        score += 1
        A = B
    else:
        print(f"Sorry, that's wrong. Final score: {score}")
        Game = False

if len(game_data.data) == 0:
    print(f"You won. Final score: {score}")