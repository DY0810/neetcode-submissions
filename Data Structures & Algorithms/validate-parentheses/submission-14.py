class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
            
        complement = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        par = []
        for ch in s:
            if ch in complement:
                if not par:
                    return False
                elif complement[ch] != par.pop():
                    return False
            else:
                par.append(ch)
                 
        return False if len(par) > 0 else True