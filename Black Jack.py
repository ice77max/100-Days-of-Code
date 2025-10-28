import random


# Determining who won
def who_won():
    print('----------------------------------------------------------')
    print(f'Your hand is {p_hand} that gives your total socre of {p_hand_score}')
    print(f'Dealers hand is {d_hand} that gives him total score of {d_hand_score}')
    print('----------------------------------------------------------')
    if p_hand_score == d_hand_score:
        print('          Draw!')
    elif p_hand_score > d_hand_score:
        print('          You win!\n          Congrats')
    elif p_hand_score < d_hand_score:
        print('          You lost!')
    print('----------        ----------')


cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
p_hand = []
p_hand_score = 0
d_hand = []
d_hand_score = 0

p_hand.append(random.choice(cards))
p_hand.append(random.choice(cards))
p_hand_score = sum(p_hand)

print(f'Your hand is {p_hand} that totals to {p_hand_score}')

# Dealers hand
d_hand.append(random.choice(cards))
d_hand.append(random.choice(cards))
d_hand_score = sum(d_hand)
print('\n')
# Debug print dealers hand
# print(d_hand)
if p_hand_score == 21:
    print('Dealer hand is ', d_hand)
    print('Black Jack!!!\nYou win!!!')

else:
    print('Dealers hand is ', d_hand[0], 'X')

    another_card = input('Would you like another card? Y or N ').lower()

    # Dealing with players cards
    end_game = 'No'
    while another_card == 'y':
        new_card = random.choice(cards)
        if new_card == 11 and p_hand_score > 10:
            new_card = 1
        p_hand.append(new_card)
        p_hand_score = sum(p_hand)
        if p_hand_score == 21:
            print('Black Jack!!!\nYou win!!!')
            another_card = 'n'
            end_game = 'Yes'
        elif p_hand_score > 21:
            print(f'Your hand is {p_hand} that totals to {p_hand_score}')
            print('Busted\nYou Lose!')
            another_card = 'n'
            end_game = 'Yes'
        else:
            print(f'Your hand is {p_hand} that totals to {p_hand_score}')
            # if
            another_card = input('Would you like another card? Y or N ').lower()

    if end_game != 'Yes':
        print('Dealers hand is ', d_hand)
        while d_hand_score < 17:
            new_card = random.choice(cards)
            if new_card == 11 and d_hand_score > 10:
                new_card = 1
            d_hand.append(new_card)
            d_hand_score = sum(d_hand)
        if d_hand_score <= 21:
            who_won()
        else:
            print('----------------------------------------------------------')
            print(f'Your hand is {p_hand} that gives your total socre of {p_hand_score}')
            print(f'Dealers hand is {d_hand} that gives him total score of {d_hand_score}')
            print('----------------------------------------------------------')
            print('          Dealer went overboard!')
            print('          You win!\n          Congrats')
            print('----------        ----------')







