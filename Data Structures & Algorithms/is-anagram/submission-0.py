class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dict_s = {}
        for i in s:
            dict_s[i] = dict_s.get(i, 0) + 1
        for i in t:
            dict_s[i] = dict_s.get(i, 0) - 1
            if dict_s[i] < 0:
                return False
        return True

        