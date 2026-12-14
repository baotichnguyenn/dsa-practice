class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        t_dict = {}
        for i in s: 
            if i not in s_dict:
                s_dict[i] = 1
            else: s_dict[i] += 1
        for i in t: 
            if i not in t_dict:
                t_dict[i] = 1
            else: t_dict[i] += 1
        if len(s_dict) != len(t_dict):
            return False
        for i in s_dict.keys():
            if i not in t_dict.keys():
                return False 
            if s_dict[i] != t_dict[i]:
                return False 
            else: 
                pass
        return True

        
            
        