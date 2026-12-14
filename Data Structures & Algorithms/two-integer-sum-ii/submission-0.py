class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        end = len(numbers)-1
        start = 0
        output = []
        while not output:
            sum = numbers[end] + numbers[start]
            if sum == target:
                output = [start+1, end+1]
            elif sum > target:
                end -= 1
            else:
                start += 1
        return output
