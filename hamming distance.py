'''

================================ Leet Code Problem =================================

class Solution:
    def hammingDistance(self, x: int, y: int) -> int:

        a = bin(x)[2:]
        b = bin(y)[2:]

        a = a.zfill(max(len(a), len(b)))
        b = b.zfill(max(len(a), len(b)))

        count = 0

        for i in range(len(a)):
            if a[i] != b[i]:
                count += 1

        return count

==================================== Test CAses =================================

'''
class Solution:
    def hammingDistance(self, x: int, y: int) -> int:

        a = bin(x)[2:]
        b = bin(y)[2:]

        a = a.zfill(max(len(a), len(b)))
        b = b.zfill(max(len(a), len(b)))

        count = 0

        for i in range(len(a)):
            if a[i] != b[i]:
                count += 1

        return count


# Run the program
x = 1
y = 4

obj = Solution()
print(obj.hammingDistance(x, y))
