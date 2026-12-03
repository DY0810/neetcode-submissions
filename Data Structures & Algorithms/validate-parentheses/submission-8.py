class Solution:
    def isValid(self, s: str) -> bool:
        complement = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        par = []
        for ch in s:
            if ch in complement:
                if len(par) == 0:
                    return False
                elif complement[ch] != par.pop():
                    return False
            else:
                par.append(ch)
                 
        return False if len(par) > 0 else True