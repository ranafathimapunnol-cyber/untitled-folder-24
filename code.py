#leetcode easy 

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        num_dict = {}
        for i, num in enumerate(nums): 
            complement = target - num
            if complement in num_dict:
                return (num_dict[complement], i)
            num_dict[num] = i
        return None
    
# Example usage:
solution = Solution()
nums = [2, 7, 11, 15]
target = 9
result = solution.twoSum(nums, target)
print(result)  