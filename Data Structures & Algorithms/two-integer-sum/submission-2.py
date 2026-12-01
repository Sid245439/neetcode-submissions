class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_dict = {}
        for ind in range(0,len(nums)):
            search_target = target - nums[ind]
            if search_target in map_dict:
                return [map_dict[search_target], ind]
            else:
                map_dict[nums[ind]] = ind
        return [0,0]
