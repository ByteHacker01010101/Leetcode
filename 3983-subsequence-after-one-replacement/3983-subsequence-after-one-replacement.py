class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
          
        n, m = len(s), len(t)
        INF = m + 1

        L = [INF] * (n + 1)
        L[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break              
            j += 1
            L[i + 1] = j

        R = [-1] * (n + 1)
        R[n] = m
        k = m - 1
        for i in range(n - 1, -1, -1):
            while k >= 0 and t[k] != s[i]:
                k -= 1
            if k < 0:
                break              
            R[i] = k
            k -= 1

        for i in range(n):
            if L[i] < R[i + 1]:
                return True
        return False