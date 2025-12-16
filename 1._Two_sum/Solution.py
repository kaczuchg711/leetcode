from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        # >>> Solution().twoSum([2, 7, 11, 15], 9)
        # [0, 1]
        >>> Solution().twoSum([2,5,5,11], 10)
        [1, 2]
        """
        num_list = range(len(nums))
        for j in num_list:
            for i in num_list[j+1:]:
                if nums[j] + nums[i] == target:
                    return [j,i]


