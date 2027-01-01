import heapq
class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        pairs = []

        for num1, num2 in zip(nums1, nums2):
            pairs.append([num1, num2])

        def sort_by_num2(pair):
            return -pair[1]

        pairs.sort(key=sort_by_num2)

        min_heap = []
        current_sum = 0
        max_score = 0

        for num1, num2 in pairs:
            heapq.heappush(min_heap, num1)
            current_sum += num1

            if len(min_heap) == k:
                max_score = max(max_score, current_sum * num2)
                current_sum -= heapq.heappop(min_heap)

        return max_score