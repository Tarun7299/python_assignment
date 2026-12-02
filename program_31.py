
# Program 31: Card Probability Analysis

def analyze_cards(cards):
    total = len(cards)

    if total == 0:
        print("No cards provided.")
        return

    aces = sum(card[:-1] == "A" for card in cards)
    face_cards = sum(card[:-1] in ["J", "Q", "K"] for card in cards)
    red_cards = sum(card[-1] in ["H", "D"] for card in cards)
    black_cards = sum(card[-1] in ["C", "S"] for card in cards)

    probabilities = {
        "Ace": aces / total,
        "Face": face_cards / total,
        "Red": red_cards / total
    }

    print("P(Ace):", probabilities["Ace"])
    print("P(Face):", probabilities["Face"])
    print("P(Red):", probabilities["Red"])

    most_frequent = max(probabilities, key=probabilities.get)

    print("Most Frequent Category:", most_frequent)
    print("P(Black):", black_cards / total)


cards = eval(input("Enter drawn cards: "))

analyze_cards(cards)
