class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i, num in enumerate(nums):
            need = target - num
            temp = nums[i+1:]
            if need in temp:
                return [i,temp.index(need)+i+1]

        # seen = {}
        # for i, num in enumerate(nums):
        #     need = target - num
        #     if need in seen:
        #         return [seen[need], i]
        #     seen[num] = i

