nums = list(map(int, input().split()))
cost = list(map(int, input().split()))

ans = float('inf')

for target in nums:

    total = 0

    for i in range(len(nums)):

        total += abs(nums[i] - target) * cost[i]

    ans = min(ans, total)

print(ans)