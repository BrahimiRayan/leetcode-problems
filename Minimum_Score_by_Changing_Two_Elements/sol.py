class Solution:
    def minimizeSum(self, nums: list[int]) -> int:
        return self.getVals(nums)

    def getVals (self , nums) : 
            if len(nums) <= 3 : return 0

            m = nums[0]
            isSame = True
            for e in nums : 
                if e == m : 
                    continue
                else : 
                    isSame = False
            
            if isSame : return 0 
            # max - thirdSmallest
            lrg = max(nums)

            
            minm = nums.copy()
            i = minm.index(min(minm))
            del minm[i]
            i = minm.index(min(minm))
            del minm[i]
            minm = min(minm)
            case1 = abs(lrg - minm)

            # thirdMax - min 
            minm = min(nums)

            maxm = nums.copy()
            i = maxm.index(max(maxm))
            del maxm[i]
            i = maxm.index(max(maxm))
            del maxm[i]

            maxm = max(maxm)
            case2 = abs(maxm - minm)

            #secondLargest - secondSmallest 
            minm = nums.copy()
            i = minm.index(min(minm))
            del minm[i]
            minm = min(minm)

            maxm = nums.copy()
            i = maxm.index(max(maxm))
            del maxm[i]
            maxm = max(maxm)

            case3 = abs(maxm - minm)

            return min(case1 , case2 , case3)

# after refactoring 
    def getVals2(self, nums):
        if len(nums) <= 3:
            return 0
        s = sorted(nums)
        case1 = s[-1] - s[2]
        case3 = s[-2] - s[1]
        case2 = s[-3] - s[0]
        return min(case1, case2, case3)
