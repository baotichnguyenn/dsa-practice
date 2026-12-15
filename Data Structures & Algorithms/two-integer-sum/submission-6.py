class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_dict = {}
        for i, element in enumerate(nums): 
            if element in sum_dict: 
                return [nums.index(sum_dict[element]), i]
            else: 
                sum_dict[target-element] = element
        return False