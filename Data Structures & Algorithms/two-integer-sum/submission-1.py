class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
            num = {}
            for i in range(len(nums)) :
                x = target - nums[i]
                if x in num:
                    return [num[x],i]
                num[nums[i]]=i
        
