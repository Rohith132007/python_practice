'''

==================================== Leet code Problem ================================

class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
      
        res = []

        for target in nums1:
            ng = -1
            target_found = False

            for num in nums2:
                if num == target:
                    target_found = True
                elif target_found:
                    if num > target:
                        ng = num
                        break
            
            res.append(ng)
        
        return res
        
================================ Test Cases ================================

'''


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:

        res = []

        for target in nums1:
            ng = -1
            target_found = False

            for num in nums2:
                if num == target:
                    target_found = True

                elif target_found:
                    if num > target:
                        ng = num
                        break

            res.append(ng)

        return res


# Main program
nums1 = [4, 1, 2]
nums2 = [1, 3, 4, 2]

obj = Solution()

result = obj.nextGreaterElement(nums1, nums2)

print("Next Greater Elements:", result)
