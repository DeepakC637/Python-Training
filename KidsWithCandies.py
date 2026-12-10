class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        greatest = max(candies)
        result = []
        for c in candies:
            result.append(c + extraCandies >= greatest)
        return result