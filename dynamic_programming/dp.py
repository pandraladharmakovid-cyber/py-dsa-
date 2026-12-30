# Problem 1 - House Robber


class Solution: 
    def rob(self, nums: list[int]) -> int:
        prev2 = 0
        prev1 = 0

        for num in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + num)

        return prev1 


def main():
    n = int(input())
    nums = list(map(int, input().split()))

    sol = Solution()
    result = sol.rob(nums)

    print(result)


if __name__ == "__main__":
    main()


# Problem 2 - Coin Change


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        return dp[amount] if dp[amount] != float('inf') else -1


def main():
    n = int(input())
    amount = int(input())
    coins = list(map(int, input().split()))

    sol = Solution()
    result = sol.coinChange(coins, amount)

    print(result)


if __name__ == "__main__":
    main()


# Problem 3 - Unique Paths


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[1] * n for _ in range(m)]

        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

        return dp[m - 1][n - 1]


def main():
    m, n = map(int, input().split())

    sol = Solution()
    result = sol.uniquePaths(m, n)

    print(result)


if __name__ == "__main__":
    main()


# Problem 4 - Climbing Stairs


class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        first = 1
        second = 2

        for _ in range(3, n + 1):
            first, second = second, first + second

        return second


def main():
    n = int(input())

    sol = Solution()
    result = sol.climbStairs(n)

    print(result)


if __name__ == "__main__":
    main()


# Problem 5 - Maximum Product Subarray


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        if not nums:
            return 0

        max_prod = nums[0]
        min_prod = nums[0]
        result = nums[0]

        for num in nums[1:]:
            candidates = (num, num * max_prod, num * min_prod)
            max_prod = max(candidates)
            min_prod = min(candidates)

            result = max(result, max_prod)

        return result


def main():
    n = int(input())
    nums = list(map(int, input().split()))

    sol = Solution()
    result = sol.maxProduct(nums)

    print(result)


if __name__ == "__main__":
    main()
