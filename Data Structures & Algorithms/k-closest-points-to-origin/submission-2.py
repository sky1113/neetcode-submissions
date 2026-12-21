class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        euclidean = lambda x: x[0] ** 2 + x[1] ** 2
        def partition(L, R):
            pivot_idx = R
            pivot_dist = euclidean(points[pivot_idx])
            left = L
            for i in range(L, pivot_idx):
                if euclidean(points[i]) < pivot_dist:
                    temp = points[left]
                    points[left] = points[i]
                    points[i] = temp
                    left += 1
            
            temp = points[left]
            points[left] = points[pivot_idx]
            points[pivot_idx] = temp
            return left

        left, right = 0, len(points) - 1
        pivot = len(points)
        while pivot != k:
            pivot = partition(left, right)
            if pivot < k:
                left = pivot + 1
            else:
                right = pivot - 1

        return points[:k]
