'''

============================== Leet code problems ===============================

class Solution:
    def maxCount(self, m: int, n: int, ops: List[List[int]]) -> int:

        min_row = m
        min_col = n

        for a, b in ops:
            min_row = min(min_row, a)
            min_col = min(min_col, b)

        return min_row * min_col
        
============================== Test cases =================================

'''


from typing import List

class Solution:
    def maxCount(self, m: int, n: int, ops: List[List[int]]) -> int:

        # Initially, assume the entire matrix
        min_row = m
        min_col = n

        # Check each operation
        for a, b in ops:

            # Find minimum row value
            min_row = min(min_row, a)

            # Find minimum column value
            min_col = min(min_col, b)

        # Return maximum elements count
        return min_row * min_col


# Create object
obj = Solution()

# Give input
m = 3
n = 3
ops = [[2, 2], [3, 3]]

result = obj.maxCount(m, n, ops)

# Print result
print("Output:", result)
