# Find the maximum profit of buying and selling a stock. 
# Buying should happen before selling.
# https://www.geeksforgeeks.org/dsa/best-time-to-buy-and-sell-stock/
# https://www.youtube.com/watch?v=excAOvwF_Wk&list=PLgUwDviBIf0rENwdL0nEH0uGom9no0nyB&index=10&pp=iAQB


# The brute force solution does not keep track of the minimum buying price and then needs
# to try all the previous days to see which day has the mimimum buying price.
def get_max_profit_Brute_Force(prices):
    max_profit = 0
    prices_length = len(prices)
    for i in range(1,prices_length-1):
        for j in range(i):
            profit = prices[i] - prices[j]
            max_profit = max(profit,max_profit)
    print(max_profit)


def get_max_profit_DP(prices):
    max_profit = 0
    min_buying_price = prices[0]
    prices_length = len(prices)
    for i in range(1,prices_length-1):
        profit = prices[i]-min_buying_price
        max_profit = max(max_profit,profit)
        min_buying_price = min(min_buying_price,prices[i-1])
    print(max_profit)

prices = [7, 10, 1, 3, 6, 9, 2]
get_max_profit_Brute_Force(prices)
get_max_profit_DP(prices)




