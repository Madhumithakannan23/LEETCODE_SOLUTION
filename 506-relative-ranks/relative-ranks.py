class Solution:
    def findRelativeRanks(self, score):
        s = sorted(score, reverse=True)
        res = []

        for n in score:
            rank = s.index(n)

            if rank == 0:
                res.append("Gold Medal")
            elif rank == 1:
                res.append("Silver Medal")
            elif rank == 2:
                res.append("Bronze Medal")
            else:
                res.append(str(rank + 1))

        return res