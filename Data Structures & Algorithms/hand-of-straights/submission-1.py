class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        
        count = Counter(hand)

        for card in sorted(hand):
            if count[card] == 0:
                continue

            for next_card in range(card, card + groupSize):
                if count[next_card] == 0:
                    return False
                
                count[next_card] -= 1

        return all(val == 0 for val in count.values())
        