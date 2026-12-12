import numpy as np
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numsSort = np.array(nums)
        numsSort = np.sort(nums)
        for i in range(len(nums)-1) :
            if numsSort[i] == numsSort[i+1] :
                return True
        return False
        