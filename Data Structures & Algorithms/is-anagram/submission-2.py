class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdict = {}
        for s_letter in s:
            sdict[s_letter] = sdict.get(s_letter, 0) + 1

        tdict = {}
        for t_letter in t:
            tdict[t_letter] = tdict.get(t_letter, 0) + 1
        
        if sdict != tdict:
            return False
        
        return True
        