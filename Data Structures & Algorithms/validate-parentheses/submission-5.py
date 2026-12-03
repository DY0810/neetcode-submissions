class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        close = {')','}',']'}
        complement = {
            ')':'(',
            '}':'{',
            ']':'['
        }
        par = []
        for ch in s:
            if ch in close and len(par) == 0:
                return False
            elif ch in close:
                prev = par.pop()
                if complement[ch] != prev:
                    return False
            else:
                par.append(ch)
                 
        return False if len(par) > 0 else True