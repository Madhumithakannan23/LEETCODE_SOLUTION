
from collections import defaultdict, deque

class Solution:
    def findLadders(self, beginWord, endWord, wordList):
        words = set(wordList)

        if endWord not in words:
            return []

        parents = defaultdict(list)
        q = deque([beginWord])
        visited = {beginWord}
        found = False

        while q and not found:
            level = set()

            for _ in range(len(q)):
                word = q.popleft()

                for i in range(len(word)):
                    for c in "abcdefghijklmnopqrstuvwxyz":
                        new = word[:i] + c + word[i+1:]

                        if new in words and new not in visited:
                            parents[new].append(word)

                            if new not in level:
                                level.add(new)
                                q.append(new)

                            if new == endWord:
                                found = True

            visited.update(level)

        ans = []

        def dfs(word, path):
            if word == beginWord:
                ans.append(path[::-1])
                return

            for p in parents[word]:
                dfs(p, path + [p])

        if found:
            dfs(endWord, [endWord])

        return ans
