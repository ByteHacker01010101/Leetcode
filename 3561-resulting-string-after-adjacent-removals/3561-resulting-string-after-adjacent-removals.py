class Solution:
    def resultingString(self, s: str) -> str:
        stk = []
        for c in s:
            if stk and abs(ord(stk[-1]) - ord(c)) in (1, 25):
                stk.pop()
            else:
                stk.append(c)
        return "".join(stk)