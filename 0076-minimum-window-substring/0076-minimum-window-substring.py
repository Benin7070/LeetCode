from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        need = Counter(t)
        missing = len(t)
        
        left = 0
        ans_left, ans_right = 0, float('inf')

        for right, char in enumerate(s):
            if need[char] > 0:
                missing -= 1
            need[char] -= 1

            while missing == 0:
                if (right - left) < (ans_right - ans_left):
                    ans_left, ans_right = left, right

                left_char = s[left]
                need[left_char] += 1
                if need[left_char] > 0:
                    missing += 1
                left += 1

        return "" if ans_right == float('inf') else s[ans_left : ans_right + 1]
