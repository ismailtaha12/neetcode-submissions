class Solution:
    def rob(self, houses: List[int]) -> int:
        if not houses:
            return 0

        num_houses = len(houses)
        if num_houses == 1:
            return houses[0]

        best_money = [0] * num_houses

        best_money[0] = houses[0]
        best_money[1] = max(houses[0], houses[1])

        for i in range(2, num_houses):
            skip_house = best_money[i - 1]
            rob_house = houses[i] + best_money[i - 2]
            best_money[i] = max(skip_house, rob_house)

        return best_money[-1]
