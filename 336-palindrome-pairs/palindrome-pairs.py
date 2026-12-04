class Solution:
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        d = {w: i for i, w in enumerate(words)}
        ans = []

        for i, w in enumerate(words):
            for j in range(len(w) + 1):
                left = w[:j]
                right = w[j:]

                if left == left[::-1]:
                    rev = right[::-1]
                    if rev in d and d[rev] != i:
                        ans.append([d[rev], i])

                if j != len(w) and right == right[::-1]:
                    rev = left[::-1]
                    if rev in d and d[rev] != i:
                        ans.append([i, d[rev]])

        return ans