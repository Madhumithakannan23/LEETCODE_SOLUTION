class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for a, b in pairs:
            parent[find(a)] = find(b)

        groups = {}

        for i in range(len(s)):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(s[i])

        res = list(s)

        for group in groups.values():
            group.sort(reverse=True)

        for i in range(len(s)):
            root = find(i)
            res[i] = groups[root].pop()

        return "".join(res)