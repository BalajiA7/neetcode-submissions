class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)
        
        # storing last index and freq of each char in s
        freq = {}
        for idx,char in enumerate(s):
            freq[char] = idx

        res = []
        end = 0
        size = 0
        for i, c in enumerate(s):
            size +=1
            end = max(end, freq[c])

            if i == end:
                res.append(size)
                size = 0
        
        # while i < n:
        #     end = freq[s[i]]
        #     j = i

        #     while j <= end:
        #         end = max(end, freq[s[j]])
        #         j+=1
            
        #     res.append(end-i+1)
        #     i = end + 1
        
        return res