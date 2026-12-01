'''

================================ leet code problem ================================

class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()

        res = 0

        for i in range(0, len(nums), 2):
            res += nums[i]

        return res
        
=============================  Test cases ==============================

'''


def arrayPairSum(nums):
    nums.sort()

    res = 0

    for i in range(0, len(nums), 2):
        res += nums[i]

    return res


# Input
nums = [1, 4, 3, 2]

# Function call
result = arrayPairSum(nums)

# Output
print(result)
