class Solution:
    def isPalindrome(self, s: str) -> bool:
        k = "".join(i.lower() for i in s if i.isalnum())
        left = 0
        right=len(k)-1
        while left<right:
            if k[left]==k[right]:
                left+=1
                right-=1
            else:
                return False
        return True
        