class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1] * len(nums)
        post = [1] * (len(nums) + 1)
        output = [0] * len(nums)
        for i in range(len(nums)-1) :
            pre[i+1] = pre[i] * nums[i]
        for i in range(len(nums)-1, -1, -1):
            post[i] = post[i+1] * nums[i]
            output[i] = pre[i] * post[i+1]
        return output