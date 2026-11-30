class Solution:
    def numRabbits(self, answers):
        count = {}
        total = 0

        for x in answers:
            if x not in count:
                count[x] = 0

            if count[x] == 0:
                total += x + 1

            count[x] += 1

            if count[x] == x + 1:
                count[x] = 0

        return total