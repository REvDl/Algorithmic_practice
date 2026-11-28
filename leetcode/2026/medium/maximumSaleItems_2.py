from typing import List
from collections import defaultdict


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        MAX_VAL = max([item[0] for item in items])
        n = len(items)
        cnt = [0] * (MAX_VAL + 1)
        factors = [item[0] for item in items]
        for factor in factors:
            cnt[factor] += 1

        div_count = [0] * (MAX_VAL + 1)
        for v in set(factors):
            for multiple in range(v, MAX_VAL + 1, v):
                div_count[v] += cnt[multiple]
            div_count[v] -= 1

        items_count = []
        for item in items:
            factor, price = item
            items_count.append((price, div_count[factor]))
        res = 0
        items_count.sort()
        min_price = min(items, key=lambda x: x[1])[1]
        for item in items_count:
            price, count = item
            if count == 0:
                continue
            if price > 2 * min_price:
                break
            take = min(count, budget // price)
            res += take * 2
            budget -= take * price
        return res + (budget // min_price)


obj = Solution()
items = [[1,6],[2,4],[3,5]]
budget = 19
print(obj.maximumSaleItems(items, budget))
