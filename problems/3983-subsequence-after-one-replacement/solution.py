class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        if m > len(t):
            return False
        zero = one = 0
        for c in t:
            if one < m and s[one] == c:
                one += 1
            if zero < m:
                one = max(one, zero + 1)
                if s[zero] == c:
                    zero += 1
            if one == m:
                return True
        return one == m
