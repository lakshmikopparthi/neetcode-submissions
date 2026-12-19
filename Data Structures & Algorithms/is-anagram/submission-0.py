class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)==len(t):
            d=dict()
            for i in s:
                if i in d:
                    d[i]+=1
                else:
                    d[i]=1
            #print(d)
            for i in t:
                if i in d:
                    d[i]-=1
                else:
                    return False
            #print(d)
            for i in d:
                if d[i]!=0:
                    return False
            return True
        return False