# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.mergeHelp(pairs, 0, len(pairs)-1)
    
    def mergeHelp(self, pairs, s, e):
        if e - s + 1 <= 1:
            return pairs

        m = (s + e) // 2
        self.mergeHelp(pairs, s, m)
        self.mergeHelp(pairs, m+1, e)
        self.merge(pairs, s, m, e)

        return pairs

    def merge(self, pairs, s, m, e):
        i = s
        l, r = 0, 0
        left = pairs[s:m+1]
        right = pairs[m+1:e+1]
        while l < len(left) and r < len(right):
            if left[l].key <= right[r].key:
                pairs[i] = left[l]
                l += 1
            else:
                pairs[i] = right[r]
                r += 1
            i += 1

        while r < len(right):
            pairs[i] = right[r]
            r += 1
            i += 1
        while l < len(left):
            pairs[i] = left[l]
            l += 1
            i += 1
                
        
        
        