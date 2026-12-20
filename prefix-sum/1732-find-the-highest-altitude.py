class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        sums = [0]

        for point in gain:
            sums.append(sums[-1] + point)

        return max(sums)