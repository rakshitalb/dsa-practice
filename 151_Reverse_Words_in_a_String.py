class Solution:
    def reverseWords(self, s: str) -> str:
        ss = s[::-1]
        ss = ss.split()
        ans =[]
        for ch in ss:
            re = ch[::-1]
            ans.append(re)
        return " ".join(ans)
