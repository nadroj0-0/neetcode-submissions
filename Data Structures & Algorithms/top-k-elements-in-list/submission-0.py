class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num = set(nums)
        dic = {x: 0 for x in num}
        for i in range(len(nums)):
            dic[nums[i]] += 1
        b = [[] for _ in range(len(nums) + 1)]
        for numb, freq in dic.items():
            b[freq].append(numb)
        result = []
        for i in range(len(b) - 1, 0, -1):
            for numb in b[i]:
                result.append(numb)
                if len(result) == k:
                    return result