# problem 1 

def longest_unique_substring(s):
  char_index ={}
  max_length=0
  start=0

  for end in range(len(s)):
    if s[end] in char_index and char_index[s[end]] >= start:
      start = char_index[s[end]]+1

    char_index[s[end]]=end
    max_length = max(max_length , end - start + 1 )

  return max_length 

print(longest_unique_substring("bbbbb"))

# problem 2 

a = [2, 3, 4, 5, 6, 7, 8, 9]
k = 3

def maxavgsubarray(a, k):
    sum = 0
    for i in range(k):
        sum += a[i]

    maxavg = sum/k

    for i in range(k, len(a)):
        sum = sum + a[i] - a[i - k]
        avg = sum/k
        if avg>maxavg:
            maxavg = avg

    print(maxavg)

maxavgsubarray(a, k)

#problem 3

a = [2, 3, 4, 5, 6, 7, 8, 9]
k = 3

def minavgsubarray(a, k):
    sum = 0
    for i in range(k):
        sum += a[i]

    minavg = sum/k

    for i in range(k, len(a)):
        sum = sum + a[i] - a[i - k]
        avg = sum/k
        if avg<minavg:
            minavg = avg

    print(minavg)

minavgsubarray(a, k)




# Q4 - SORT ARRAY BY PARITY


def sort_array_by_parity(nums):
    left = 0
    right = len(nums) - 1

    while left < right:

        while left < right and nums[left] % 2 == 0:
            left += 1

        while left < right and nums[right] % 2 == 1:
            right -= 1

        if left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    return nums


n = int(input())
nums = list(map(int, input().split()))

result = sort_array_by_parity(nums)

print(*result)


# Q5 - BEST TIME TO BUY AND SELL STOCK II


def max_profit(prices):
    profit = 0

    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]

    return profit


n = int(input())
prices = list(map(int, input().split()))

print(max_profit(prices))



# Q6 - ROTATE IMAGE 90 DEGREES CLOCKWISE


def rotate(matrix):
    n = len(matrix)

    # Transpose the matrix
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

    # Reverse every row
    for row in matrix:
        row.reverse()


n = int(input())

matrix = []

for _ in range(n):
    matrix.append(list(map(int, input().split())))

rotate(matrix)

for row in matrix:
    print(*row)



# Q7 - TWO SUM


def two_sum(nums, target):
    seen = {}

    for i in range(len(nums)):
        need = target - nums[i]

        if need in seen:
            return [seen[need], i]

        seen[nums[i]] = i

    return []


n = int(input())
nums = list(map(int, input().split()))
target = int(input())

result = two_sum(nums, target)

print(*result)


# Q8 - CONTAINS DUPLICATE


def contains_duplicate(nums):
    seen = set()

    for num in nums:
        if num in seen:
            return True

        seen.add(num)

    return False


n = int(input())
nums = list(map(int, input().split()))

print("true" if contains_duplicate(nums) else "false")


# Q9 - MAXIMUM SUBARRAY (KADANE'S ALGORITHM)


def max_subarray(nums):
    best = nums[0]
    current = nums[0]

    for i in range(1, len(nums)):
        if current < 0:
            current = nums[i]
        else:
            current += nums[i]

        if current > best:
            best = current

    return best


n = int(input())
nums = list(map(int, input().split()))

print(max_subarray(nums))


# Q10 - MERGE SORTED ARRAY


def merge(nums1, m, nums2, n):
    i = m - 1
    j = n - 1
    k = m + n - 1

    while i >= 0 and j >= 0:
        if nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1

        k -= 1

    while j >= 0:
        nums1[k] = nums2[j]
        j -= 1
        k -= 1

    return nums1


m = int(input())
n = int(input())
nums1 = list(map(int, input().split()))
nums2 = list(map(int, input().split()))

result = merge(nums1, m, nums2, n)

print(*result)


# Q11 - MOVE ZEROES


def move_zeroes(nums):
    left = 0

    for right in range(len(nums)):
        if nums[right] != 0:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1

    return nums


n = int(input())
nums = list(map(int, input().split()))

result = move_zeroes(nums)

print(*result)


# Q12 - CONTAINS DUPLICATE II


def contains_nearby_duplicate(nums, k):
    seen = {}

    for i in range(len(nums)):
        if nums[i] in seen and i - seen[nums[i]] <= k:
            return True

        seen[nums[i]] = i

    return False


n = int(input())
k = int(input())
nums = list(map(int, input().split()))

print("true" if contains_nearby_duplicate(nums, k) else "false")


# Q13 - MAXIMUM PRODUCT OF TWO ELEMENTS IN AN ARRAY


def max_product(nums):
    nums.sort()

    return nums[-1] * nums[-2]


n = int(input())
nums = list(map(int, input().split()))

print(max_product(nums))


# Q14 - REMOVE ELEMENT


def remove_element(nums, val):
    i = 0

    for num in nums:
        if num != val:
            nums[i] = num
            i += 1

    return i


n = int(input())
val = int(input())
nums = list(map(int, input().split()))

result = remove_element(nums, val)

print(result)


# Q15 - MINIMUM SIZE SUBARRAY SUM


def min_subarray_len(target, nums):
    left = 0
    total = 0
    min_len = float('inf')

    for right in range(len(nums)):
        total += nums[right]

        while total >= target:
            min_len = min(min_len, right - left + 1)
            total -= nums[left]
            left += 1

    return min_len if min_len != float('inf') else 0


n = int(input())
target = int(input())
nums = list(map(int, input().split()))

print(min_subarray_len(target, nums))
