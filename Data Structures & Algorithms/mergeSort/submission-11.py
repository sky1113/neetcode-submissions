# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        if pairs:
            return self.mergeHelp(pairs, 0, len(pairs)-1)
        else:
            return []

    def mergeHelp(self, pairs, s, e):
        if e - s + 1 <= 1:
            return pairs
        m = (s + e) // 2
        self.mergeHelp(pairs, s, m)
        self.mergeHelp(pairs, m+1, e)
        self.merge(pairs, s, m, e)

        return pairs

    def merge(self, pairs, s, m, e):
        arr1, arr2 = pairs[s:m+1], pairs[m+1:e+1]
        i, j, k = s, 0, 0
        while j < len(arr1) and k < len(arr2):
            if arr1[j].key <= arr2[k].key:
                pairs[i] = arr1[j]
                j += 1
            else:
                pairs[i] = arr2[k]
                k += 1
            i += 1

        while j < len(arr1):
            pairs[i] = arr1[j]
            j += 1
            i += 1
        while k < len(arr2):
            pairs[i] = arr2[k]
            k += 1
            i += 1
