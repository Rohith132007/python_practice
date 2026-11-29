'''

================================== Leet Code Problem ==================================

class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:

        s = s.replace("-", "").upper()

        result = ""

        for i in range(len(s)):
            if i > 0 and (len(s) - i) % k == 0:
                result += "-"

            result += s[i]

        return result
        
================================  Test Cases =================================

'''


class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:

        # Remove dashes and convert to uppercase
        s = s.replace("-", "").upper()

        # Create an empty result string
        result = ""

        # Check each character
        for i in range(len(s)):

            # Add dash after every k characters
            if i > 0 and (len(s) - i) % k == 0:
                result += "-"

            # Add current character
            result += s[i]

        # Return final formatted string
        return result


# Create object
obj = Solution()

# Input
s = "5F3Z-2e-9-w"
k = 4

# Call function
answer = obj.licenseKeyFormatting(s, k)

# Print output
print("Formatted License Key:", answer)
