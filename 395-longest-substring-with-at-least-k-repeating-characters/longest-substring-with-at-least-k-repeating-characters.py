class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0

        for ch in set(s):
            if s.count(ch) < k:
                return max(self.longestSubstring(x, k) for x in s.split(ch))

        return len(s)