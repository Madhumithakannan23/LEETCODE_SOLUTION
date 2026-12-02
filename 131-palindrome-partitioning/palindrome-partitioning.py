
class Solution:
    def partition(self, s):
        ans = []

        def dfs(start, path):
            if start == len(s):
                ans.append(path[:])
                return

            for i in range(start, len(s)):
                word = s[start:i+1]

                if word == word[::-1]:
                    path.append(word)
                    dfs(i+1, path)
                    path.pop()

        dfs(0, [])
        return ans
