class Solution:
    def discountPrices(self, sentence: str, discount: int) -> str:
        words = sentence.split(" ")
        ans = []

        for w in words:
            if w.startswith("$") and w[1:].isdigit():
                price = int(w[1:])
                new_price = price * (100 - discount) / 100
                ans.append("$" + format(new_price, ".2f"))
            else:
                ans.append(w)

        return " ".join(ans)