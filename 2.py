class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n-1
        mw = 0

        while l < r:
            width = r-l
            ht = min(height[l], height[r])
            cw = width * ht
            mw = max(mw, cw)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return mw
    
if __name__ == "__main__":
    sol = Solution()
    res = sol.maxArea([1,8,6,2,5,4,8,3,7])
    print(res)