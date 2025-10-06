cards = [10,10,10,10,9,9,9,9,8,7,6,5,4,3,2,1]
exp = 8
def confirm_repeat_cards(loc):
    if loc-1 >= 0 and cards[loc-1] == cards[loc]:
        return "left"
    else:
        return "found"
def locate_card(card,exp):
    start , end = 0, len(card)-1
    while start <= end:
        mid = (start+end) // 2
        if card[mid] == exp:
            check_repeat = confirm_repeat_cards(mid)
            if check_repeat == "found":
                return mid
            else:
                end = mid -1
                continue
        if card[mid] > exp:
            start = mid + 1
        if card[mid] < exp:
            end = mid - 1
    return "Num not in list/empty"
print(locate_card(cards,exp))