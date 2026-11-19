# My Approach to Solving the Problem

This problem was very tricky. A large part of the difficulty came from the poor description and explanation of the problem. At first, I only noticed the following:

- It is sufficient to choose any two numbers to make the low score equal to 0.
- If `nums` has a length of 3 or less, the minimum score is automatically 0.

```python
if len(nums) <= 3:
    return 0
```

- If the array contains only the same number repeated, its minimum score is also 0.

```python
m = nums[0]
isSame = True
for e in nums:
    if e == m:
        continue
    else:
        isSame = False

if isSame:
    return 0
```

- The only thing left is to find the highest number minus the minimum one to get the high score.

But that was not all. After running my first program, I discovered that:

- The two numbers to change were not randomly selected — they should be the two smallest numbers.
- Those numbers should then be changed to the third minimum + 1.
- Then find the max and the min in the new list, and bingo!

```python
lrg = max(nums)

minm = nums.copy()
# get the index of the smallest and remove it
i = minm.index(min(minm))
del minm[i]
# get the index of the second smallest and remove it
i = minm.index(min(minm))
del minm[i]
minm = min(minm)
case1 = abs(lrg - minm)
```

The first tests passed well until test 47/77:

`nums = [1, 2, 3, 100, 101]`

My algorithm: remove 1 and 2, set them to 3 + 1 = 4 → `[4, 4, 3, 100, 101]` → range = 101 − 3 = 98.

The optimum is to set 100 and 101 to something inside [1, 3] → leftover `{1, 2, 3}` → range = 3 − 1 = 2.

So now it occurred to me why this problem is rated Medium. I started to see the bigger picture. After a long think and enumerating examples in my head, I found that besides the edge cases and the first case, there are two more cases:

- Remove the 2 largest → leftover range = thirdLargest − min

```python
# thirdMax - min
minm = min(nums)

maxm = nums.copy()
i = maxm.index(max(maxm))
del maxm[i]
i = maxm.index(max(maxm))
del maxm[i]

maxm = max(maxm)
case2 = abs(maxm - minm)
```

- Remove 1 smallest and 1 largest → leftover range = secondLargest − secondSmallest

```python
# secondLargest - secondSmallest
minm = nums.copy()
i = minm.index(min(minm))
del minm[i]
minm = min(minm)

maxm = nums.copy()
i = maxm.index(max(maxm))
del maxm[i]
maxm = max(maxm)

case3 = abs(maxm - minm)
```

Then we simply return the minimum of the three values:

```python
return min(case1, case2, case3)
```

After refactoring the code:

```python
def getVals2(self, nums):
    if len(nums) <= 3:
        return 0

    s = sorted(nums)
    case1 = s[-1] - s[2]   # remove 2 smallest
    case3 = s[-2] - s[1]   # remove 1 smallest + 1 largest
    case2 = s[-3] - s[0]   # remove 2 largest
    return min(case1, case2, case3)
```

- We sort the array.
- We compute the three cases.
- We return the minimum of the three.