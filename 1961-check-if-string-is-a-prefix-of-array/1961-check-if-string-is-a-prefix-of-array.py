class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)

        for word in words:
            if not s.startswith(word, i):
                return False
            i += len(word)
            if i == n:
                return True

        return False