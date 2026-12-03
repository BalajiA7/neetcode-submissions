class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        
        # preparing hm
        hm = {}
        for card in hand:
            hm[card] = hm.get(card, 0) + 1

        # finding sequence of group
        for start in sorted(hm):
            count = hm[start]
            if count == 0:
                continue

            for card in range(start, start+groupSize):
                if hm.get(card, 0) < count:
                    return False
                hm[card] -= count

        return True