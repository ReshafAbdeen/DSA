# class Solution:
#     def isPalindrom(self, x: int) -> bool:
#         result = 0
#         original = x
#         while x > 0:
#             ld = x % 10 
#             result = (result * 10) + ld
#             x = x // 10
#         return result == original

# if __name__ == "__main__":
#     sol = Solution()
#     res = sol.isPalindrom(121)
#     print(res)


class Solution:
    def isPalindrom(self, x: int) -> bool:
        # if x < 0 or ( x % 10 == 0 and x < 0):
        #     return "False"
        r = str(x)
        k = r[::-1]
        return k == r
       
if __name__ == "__main__":
    sol = Solution()
    res = sol.isPalindrom(-121)
    print(res)
    