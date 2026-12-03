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
                else:
                    prev = par.pop()
                    if complement[ch] != prev:
                        return False
            else:
                par.append(ch)
                 
        return False if len(par) > 0 else True