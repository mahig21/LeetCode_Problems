"""
Code Description:
This script finds the "single number" in an array of integers.
Given an array where every element appears twice except for one, 
this program identifies and returns that unique element. 
It takes space-separated integers as input from the user, processes 
the array using the Solution class, and prints the non-repeated number.
"""

class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in nums:
            if nums.count(i) == 1:
                return i
if __name__ == "__main__":

    user_input = input("Enter the numbers separated by spaces (e.g., 4 1 2 1 2): ")
    
    # 2. Convert the input string into a list of integers
    nums_list = list(map(int, user_input.split()))
    
    # 3. Instantiate the class
    solution = Solution()
    
    # 4. Call the function
    result = solution.singleNumber(nums_list)
    
    # 5. Print the output
    print(f"The single number is: {result}")