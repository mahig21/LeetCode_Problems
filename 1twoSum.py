"""
Given an array of integers 'nums' and an integer 'target',
this program finds and returns the indices of the two 
numbers that add up to the 'target'.

Assumptions:
- Each input will have exactly one solution.
- The same element cannot be used twice.
- The answer can be returned in any order.
"""
class Solution(object):
    def twoSum(self, nums, target):
        index = [] 
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    index.append(i)
                    index.append(j)
                    return index 

solution = Solution()

my_nums = [2, 7, 11, 15]
my_target = 9

result = solution.twoSum(my_nums, my_target)

print(f"The indices that add up to {my_target} are: {result}")