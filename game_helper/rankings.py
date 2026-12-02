def card_counter(hand:list[tuple]):
    dic ={}
    for card in hand:
        if card[0] not in dic:
            dic[card[0]] = 1
        else:
            dic[card[0]] += 1
    return dic

def sort_hand(hand:list[tuple]):
    new_hand = sorted(hand, key = lambda k : k[0])
    return new_hand



def flush(hand:list[tuple]):
    for i in range(len(hand)-1):
        if hand[i][1] != hand[i+1][1]:
            return
    return True


def full_house(hand:list[tuple]):
    three = three_of_a_kind(hand)
    two = two_of_two(hand)
    if three and two_of_two:
        return three
    return 0

def four_of_a_kind(hand:list[tuple]):
    hand_dictionary = card_counter(hand)
    for card,num in hand_dictionary.items():
        if num == 4:
            return card
    return 0
    
def three_of_a_kind(hand:list[tuple])->int:
    hand_dictionary = card_counter(hand)
    for card,num in hand_dictionary.items():
        if num == 3:
            return card
    return 0

def two_of_two(hand:list[tuple]):
    zoog = two_of_a_kind(hand)
    if len(zoog) == 0:
        return 
    if len(zoog) == 2:
        return sorted(zoog,reverse= True)
    return 

def two_of_a_kind(hand:list[tuple])->list:
    hand_dictionary = card_counter(hand)
    couple =[]
    for card,num in hand_dictionary.items():
        if num >= 2:
            couple.append(card)
    if len(couple) == 2:
        return couple
    if len(couple) == 1:
        return couple
    else:
        return []
    

def biggest_card(hand:list[tuple])->tuple:
    return sort_hand(hand)[4]

    
def get_rank(hand:list[tuple])->int:
    if four_of_a_kind(hand):
        return 8
    if full_house(hand):
        return 7
    if flush(hand):
        return 6
    if three_of_a_kind(hand):
        return 4
    if two_of_two(hand):
        return 3
    if two_of_a_kind(hand):
        return 2
    else:
        return 1



    


    
