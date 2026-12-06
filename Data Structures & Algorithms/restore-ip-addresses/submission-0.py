class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res = []

        if len(s) > 12:
            return res

        def backtrack(i: int, dots: int, curr_IP: str):
            if dots > 4:
                return 
            if i == len(s) and dots == 4:
                res.append(curr_IP[:-1])
                return

            for j in range(i, min(i+3, len(s))):
                seg = s[i:j+1]
                if len(seg) > 1 and seg[0] == "0":
                    continue
                if int(s[i:j+1]) < 256:
                    backtrack(j+1,dots +1, curr_IP + s[i:j+1] + ".")
        backtrack(0,0,"")
        return res
            
        