class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = 0
            countT[t[i]] = 0
        for j in range(len(t)):
            countS[s[j]] += 1
            countT[t[j]] += 1
        return countS == countT