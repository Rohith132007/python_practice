'''

================================== Leet Code Problem =================================

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = [[1]]

        for _ in range(numRows - 1):
            dummy_row = [0] + res[-1] + [0]
            row = []

            for i in range(len(res[-1]) + 1):
                row.append(dummy_row[i] + dummy_row[i+1])
            res.append(row)
        
        return res

================================ Test Cases =================================

'''


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = [[1]]

        for _ in range(numRows - 1):
            dummy_row = [0] + res[-1] + [0]
            row = []

            for i in range(len(res[-1]) + 1):
                row.append(dummy_row[i] + dummy_row[i + 1])

            res.append(row)

        return res


# Get input from user
numRows = int(input("Enter number of rows: "))

# Create object
obj = Solution()

# Call the function
result = obj.generate(numRows)

# Print output
print(result)
