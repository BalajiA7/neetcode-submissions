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
            while start in hm:
                grpStart = start
                k = groupSize
                while k > 0:
                    if grpStart in hm and hm[grpStart] > 0:
                        hm[grpStart] -= 1
                        if hm[grpStart] == 0:
                            del hm[grpStart]
                        k-=1
                        grpStart +=1
                    else:
                        return False

        return True