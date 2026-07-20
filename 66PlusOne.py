"""
Code Description:
This script increments a large integer represented as an array of digits by one.
It takes an array of digits (where each element is a single digit of the number), 
combines them into a single integer, adds one to that value, and then converts 
the result back into an array of individual digits.
"""

class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        str1 = ""
        for i in digits:
            str1 += str(i)
        return list(map(int, str(int(str1) + 1)))

# --- Execution and Input Handling ---
if __name__ == "__main__":
    # 1. Take input from the user
    user_input = input("Enter the digits separated by spaces (e.g., 1 2 3): ")
    
    # 2. Convert the input string into a list of integers
    digits_list = list(map(int, user_input.split()))
    
    # 3. Instantiate the class
    solution = Solution()
    
    # 4. Call the function
    result = solution.plusOne(digits_list)
    
    # 5. Print the output
    print(f"The result after adding one is: {result}")