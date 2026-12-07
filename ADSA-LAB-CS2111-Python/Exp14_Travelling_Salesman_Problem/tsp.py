def tsp_dp(mask, pos, n, dp, dist):
    if mask == (1 << n) - 1:
        return dist[pos][0]
    if dp[mask][pos] != -1:
        return dp[mask][pos]
    ans = float('inf')
    for city in range(n):
        if (mask & (1 << city)) == 0:
            ans = min(ans, dist[pos][city] + tsp_dp(mask | (1 << city), city, n, dp, dist))
    dp[mask][pos] = ans
    return ans

if __name__ == "__main__":
    dist = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    n = len(dist)
    dp = [[-1] * n for _ in range(1 << n)]
    print(f"Optimal TSP Tour Minimum Cost: {tsp_dp(1, 0, n, dp, dist)}")
