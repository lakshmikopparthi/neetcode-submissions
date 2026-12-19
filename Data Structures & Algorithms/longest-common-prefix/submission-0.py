class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        l=list()
        for i,c in enumerate(strs[0]):
            for s in strs[1:]:
                if len(s)<=i or s[i]!=c:
                    return "".join(l)                 
            l.append(c)
        return "".join(l)
        