#
# @lc app=leetcode id=27 lang=python3
#
# [27] Remove Element
#

# @lc code=start
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        n = len(nums)
        # edge cases 
        if nums == []:
            return 0
        # occurance of val
        k = nums.count(val)
        # business logic remove element in-place
        for _ in range(k) :
            nums.remove(val)
        # return the output
        return n-k



        
# @lc code=end

