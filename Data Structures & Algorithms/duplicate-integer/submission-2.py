class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dup_dict = {}
        for i in nums: 
            if i not in dup_dict:
                dup_dict[i] = 1
            else: 
                return True
        return False
        