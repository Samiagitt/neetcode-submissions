class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countT={}
        countS={}
        for ch1 in s:
            if ch1 in countS:
                countS[ch1]+=1
            else:
                countS[ch1]=1
        
        for ch2 in t:
            if ch2 in countT:
                countT[ch2]+=1
            else:
                countT[ch2]=1
        
        if countS!=countT:
            return False
        else:
            return True