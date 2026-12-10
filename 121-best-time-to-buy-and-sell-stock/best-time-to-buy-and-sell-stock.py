class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min = float(inf)
        max = 0
        for i in prices:
            if i < min:
                min = i
            elif i-min>max:
                max = i-min
        return max