class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_list = sorted(s1)
        for l in range(0, len(s2) - len(s1) + 1):
            s2_substring_list = sorted(s2[l:l + len(s1)])
            if s1_list == s2_substring_list:
                return True
        return False