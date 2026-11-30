'''

====================================== Leet Code Problem ==================================

class Solution:
    def convertToBase7(self, num: int) -> str:

        if num == 0:
            return "0"

        negative = num < 0
        num = abs(num)

        res = ""

        while num > 0:
            rem = num % 7
            res = str(rem) + res
            num = num // 7

        if negative:
            res = "-" + res

        return res

====================================== Test Cases =========================================

'''


class Solution:
    def convertToBase7(self, num: int) -> str:

        if num == 0:
            return "0"

        negative = num < 0
        num = abs(num)

        res = ""

        while num > 0:
            rem = num % 7
            res = str(rem) + res
            num = num // 7

        if negative:
            res = "-" + res

        return res


# Run in VS Code
num = 100
obj = Solution()
print(obj.convertToBase7(num))
