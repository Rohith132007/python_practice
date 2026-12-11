'''

===================================== Leetcode Problem =================================

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        res = []

        def backtrack(s, open_count, close_count):

            if len(s) == 2 * n:
                res.append(s)
                return

            if open_count < n:
                backtrack(s + "(", open_count + 1, close_count)

            if close_count < open_count:
                backtrack(s + ")", open_count, close_count + 1)

        backtrack("", 0, 0)

        return res
        
================================ Test Case ===============================

'''


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        # Store all valid combinations
        res = []

        # Function to generate parentheses
        def backtrack(s, open_count, close_count):

            # Stop when all brackets are added
            if len(s) == 2 * n:
                res.append(s)
                return

            # Add opening bracket
            if open_count < n:
                backtrack(s + "(", open_count + 1, close_count)

            # Add closing bracket
            if close_count < open_count:
                backtrack(s + ")", open_count, close_count + 1)

        # Start with empty string
        backtrack("", 0, 0)

        return res

obj = Solution()

n = 3

answer = obj.generateParenthesis(n)

print("Input:", n)
print("Output:", answer)
