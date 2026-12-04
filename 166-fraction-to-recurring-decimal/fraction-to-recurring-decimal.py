class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"

        ans = ""

        if (numerator < 0) != (denominator < 0):
            ans += "-"

        a = abs(numerator)
        b = abs(denominator)

        ans += str(a // b)
        rem = a % b

        if rem == 0:
            return ans

        ans += "."
        seen = {}

        while rem:
            if rem in seen:
                pos = seen[rem]
                ans = ans[:pos] + "(" + ans[pos:] + ")"
                break

            seen[rem] = len(ans)
            rem *= 10
            ans += str(rem // b)
            rem %= b

        return ans