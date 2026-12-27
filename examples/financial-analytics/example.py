def returns(prices):
    if any(p <= 0 for p in prices):
        raise ValueError('Prices must be positive')
    return [(b/a-1)*100 for a,b in zip(prices,prices[1:])]

if __name__ == '__main__':
    print(returns([100,105,102]))
