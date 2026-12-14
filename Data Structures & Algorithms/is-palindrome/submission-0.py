class Solution:
    def isPalindrome(self, s: str) -> bool:
        seen = []
        s = ''.join(char.lower() for char in s if char.isalnum())
        l = len(s)
        for i in range(l) :
            if i < l//2:
                seen.append(s[i])
            elif i >= (l + 1) // 2:
                x = seen.pop()
                if x != s[i] : return False
        return True 

            