class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num = set(nums)
        result = 0
        for i in num:
            if i - 1 not in num:
                curr = 1
                while i + curr in num:
                    curr += 1
                result = max(result, curr)
        return result
            