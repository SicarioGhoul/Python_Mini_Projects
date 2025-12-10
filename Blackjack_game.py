import random
def adjust_for_ace(cards, score):
    while score > 21 and 11 in cards:
        cards[cards.index(11)] = 1
        score = score - 10
    return score
def blackJack():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    choice = input("Do you want to play a game of Blackjack? (y/n): ")
    next_choice = True
    if choice == "y":
        My_cards = random.sample(cards,2)
        print("Your cards: ", My_cards)
        score = sum(My_cards)
        score = adjust_for_ace(My_cards, score)
        print("Current score: ", score)
        Computer_cards =  random.sample(cards,1)
        score_comp = Computer_cards[0]
        score_comp = adjust_for_ace(Computer_cards, score_comp)
        print("Computer first card: ", Computer_cards)

        while next_choice:
            Next_card_choice = input("Type y to get another card, type n to pass: ")
            if Next_card_choice == "y":
                Next_card = random.choice(cards)
                My_cards.append(Next_card)
                score = score + Next_card
                score = adjust_for_ace(My_cards, score)
                print("Your cards:", My_cards)
                print("Current score: ", score)
                print("Computer first card: ", Computer_cards)
                if score > 21:
                    print("You Lose!")
                    next_choice = False
            elif Next_card_choice == "n":
                while score_comp < 17:
                    computer_next_card = random.choice(cards)
                    Computer_cards.append(computer_next_card)
                    score_comp = score_comp + computer_next_card
                    score_comp = adjust_for_ace(Computer_cards, score_comp)
                print("Your cards: ", My_cards)
                print("Current score: ", score)
                print("Computer cards: ", Computer_cards)
                print("Computer score: ", score_comp)
                if score_comp > 21:
                    print("You Win!")
                elif score_comp < score:
                    print("You Win!")
                elif score_comp == score:
                    print("Draw!")
                else:
                    print("You Lose!")
                next_choice = False
        blackJack()
    else:
        print("Thank you for playing")

blackJack()
